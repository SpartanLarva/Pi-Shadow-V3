"""Append-only file store for the V3 ledger (Phase 1B, step 1). The ONLY I/O of the ledger; operates on the path it is given.

Single logical writer: every append takes an exclusive flock, re-reads whatever other writers appended, validates against the
fresh state, writes ONE canonical line, fsyncs, and only then updates the in-memory state (a caller learns the new head only
after the data is durable). No unlink of ledger data.

Recovery (Revision 2): only a demonstrably incomplete trailing frame (bytes after the last '\\n') is copied to a quarantine file
(write-all + fsync BEFORE the original is truncated) and truncated. A COMPLETE line that fails to parse / chain / apply is NEVER
repaired: the ledger becomes DEGRADED (LedgerDegraded) and refuses all appends.

Intent-marker protocol (persistent, write-AHEAD): before the FIRST ledger byte of any append the store creates the marker
`<path>.uncertain` holding everything needed to judge that attempt (seq, old offset/head, sha256 and length of the line, ts),
write-all + fsync(marker) + fsync(directory). If any of that fails, the append does NOT start (the marker is renamed to
`.uncertain.aborted.<ns>`; the handle degrades). Only after the ledger fsync succeeds is the marker removed (unlink + fsync dir).
So there is no instant at which ledger bytes may exist without a durable marker. If the process dies or an operation fails
anywhere between marker creation and marker removal, the marker remains and EVERY new handle, every other process sharing the
file (checked INSIDE the flock) and `load_state` (shared flock, marker checked inside it) refuse with LedgerDegraded.
Only the explicit `recover_uncertain()` (operator action) clears it: the file must prove the old head (ABSENT; a partial tail is
quarantined first) or end exactly with the attempted line (LANDED). An invalid, incomplete or unreadable marker is NEVER evidence: it
leaves the ledger DEGRADED with marker and ledger bytes untouched for operator inspection. Anything not proven stays DEGRADED. Resolved markers are kept as
evidence (`.uncertain.resolved.<ns>`); the normal success path removes its own marker (the ledger chain is the evidence there).
If the append is durable but the marker could not be removed, the committed envelope is still returned and the handle degrades.
Limits: a process kill is covered; loss of power / fsync-reporting semantics of the OS are not: recovery trusts what the OS shows.
"""
import base64
import binascii
import fcntl
import hashlib
import os
import threading
import time
from datetime import datetime, timezone

import ledger_v3 as lv
import strict_json as sj

MARKER_SUFFIX = '.uncertain'


class LedgerDegraded(Exception):
    pass


class HeadMoved(Exception):
    pass


def utcnow():
    return datetime.now(timezone.utc).replace(tzinfo=None, microsecond=0)


def _pread_all(fd, off, n):
    buf = bytearray()
    while len(buf) < n:
        chunk = os.pread(fd, n - len(buf), off + len(buf))
        if not chunk:
            break
        buf += chunk
    return bytes(buf)


def _write_all(fd, data, off):
    """pwrite until everything is written. A zero/negative progress is a FAILURE (never an endless loop)."""
    view, done = memoryview(data), 0
    while done < len(data):
        n = os.pwrite(fd, view[done:], off + done)
        if n <= 0:
            raise OSError(5, 'pwrite made no progress')
        done += n


def _fsync_dir(path):
    dfd = os.open(os.path.dirname(os.path.abspath(path)) or '.', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
    try:
        os.fsync(dfd)
    finally:
        os.close(dfd)


def _marker_path(path):
    return path + MARKER_SUFFIX


def _genesis(prefix_len, prefix_sha256):
    return prefix_sha256 if prefix_len else lv.GENESIS_EMPTY


def _consume(state, data):
    """Apply every COMPLETE line of `data` to `state`. Returns (bytes_consumed, incomplete_tail). Raises LedgerDegraded."""
    pos = 0
    while True:
        nl = data.find(b'\n', pos)
        if nl < 0:
            return pos, data[pos:]
        try:
            lv.apply_envelope(state, lv.parse_line(data[pos:nl]))
        except lv.LedgerRuleError as e:
            raise LedgerDegraded('complete record after seq %d is invalid: %s' % (state.seq, e)) from None
        pos = nl + 1


def _check_prefix(data, prefix_len, prefix_sha256):
    if prefix_len and (len(data) < prefix_len or hashlib.sha256(data[:prefix_len]).hexdigest() != prefix_sha256 or data[prefix_len - 1] != 10):
        raise LedgerDegraded('frozen legacy prefix missing or modified')


def _quarantine_bytes(path, seq, tail):
    """Copy `tail` into a NEW quarantine file: write-all + fsync file + fsync dir. Raises OSError; the caller must not truncate then."""
    qpath = '%s.quarantine.%d.%d' % (path, seq, time.time_ns())
    qfd = os.open(qpath, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_CLOEXEC, 0o600)
    try:
        _write_all(qfd, tail, 0)
        os.fsync(qfd)
    finally:
        os.close(qfd)
    _fsync_dir(qpath)
    return qpath


def _abort_intent(path):
    """The append never started: keep the marker as evidence under another name (best effort; if this fails the marker stays = degraded)."""
    try:
        os.rename(_marker_path(path), '%s.aborted.%d' % (_marker_path(path), time.time_ns()))
        _fsync_dir(path)
    except OSError:
        pass


def _create_intent(path, info):
    """Durable intent marker. NO error is swallowed: raises OSError if the marker is not completely durable (then the append must not start)."""
    mfd = os.open(_marker_path(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_CLOEXEC, 0o600)
    try:
        try:
            _write_all(mfd, sj.canonical(info) + b'\n', 0)
            os.fsync(mfd)
        finally:
            os.close(mfd)
        _fsync_dir(path)
    except BaseException:
        _abort_intent(path)
        raise


def _resolve_intent(path):
    """Append is durable: remove the marker and make that removal durable."""
    os.unlink(_marker_path(path))
    _fsync_dir(path)


def load_state(path, prefix_len=0, prefix_sha256=None):
    """Read-only snapshot. Takes a SHARED flock (waits for any in-flight append) and checks the uncertain-write marker INSIDE the lock, so
    it can never return a snapshot taken during an append. Writes nothing; an incomplete tail is ignored. Returns (State, tail_bytes)."""
    fd = os.open(path, os.O_RDONLY | os.O_CLOEXEC)
    try:
        fcntl.flock(fd, fcntl.LOCK_SH)
        if os.path.exists(_marker_path(path)):
            raise LedgerDegraded('uncertain append marker present: recover_uncertain() required')
        data = _pread_all(fd, 0, os.fstat(fd).st_size)
    finally:
        os.close(fd)
    _check_prefix(data, prefix_len, prefix_sha256)
    st = lv.State(_genesis(prefix_len, prefix_sha256))
    _, tail = _consume(st, data[prefix_len:])
    return st, tail


_MARKER_KEYS = frozenset({'seq', 'old_offset', 'old_head', 'line_len', 'line_sha256', 'line_b64', 'ts'})
# The marker carries the intended line itself (base64) so a partial tail can be proven to be an exact prefix of it.
# Largest marker: line <= MAX_LINE_BYTES (1 MiB) -> base64 ~1.4 MiB + ~250 B of metadata; limit 2 MiB.
MARKER_MAX_BYTES = 1 << 21


def _read_marker(raw, prefix_len):
    """Strictly validate the intent marker. Returns the dict or raises LedgerDegraded. NOTHING is inferred from an invalid marker."""
    def bad(why):
        raise LedgerDegraded('uncertain marker invalid (%s): kept untouched for operator inspection' % why)
    if not raw.endswith(b'\n'):
        bad('not newline-terminated / incomplete')
    try:
        m = sj.parse_canonical(raw[:-1], max_bytes=MARKER_MAX_BYTES)
    except sj.StrictJSONError as e:
        bad(str(e))
    if set(m) != _MARKER_KEYS:
        bad('key set')
    ints = (('seq', 1, 1 << 62), ('old_offset', prefix_len, 1 << 62), ('line_len', 1, lv.MAX_LINE_BYTES))
    for k, lo, hi in ints:
        if type(m[k]) is not int or not lo <= m[k] <= hi:
            bad(k)
    for k in ('old_head', 'line_sha256'):
        if not isinstance(m[k], str) or not lv._H64.fullmatch(m[k]):
            bad(k)
    try:
        lv.parse_ts(m['ts'])
    except lv.LedgerRuleError:
        bad('ts')
    if not isinstance(m['line_b64'], str):
        bad('line_b64')
    try:
        line = base64.b64decode(m['line_b64'].encode('ascii'), validate=True)
    except (binascii.Error, UnicodeEncodeError, ValueError):
        bad('line_b64 encoding')
    if len(line) != m['line_len'] or hashlib.sha256(line).hexdigest() != m['line_sha256'] or not line.endswith(b'\n'):
        bad('line_b64 does not match line_len / line_sha256')
    try:
        env = lv.parse_line(line[:-1])                 # a valid canonical envelope whose own hash verifies
    except lv.LedgerRuleError as e:
        bad('intended line is not a valid envelope: %s' % (e,))
    if env['seq'] != m['seq'] or env['prev'] != m['old_head'] or env['ts'] != m['ts']:
        bad('intended envelope seq/prev/ts differ from the marker metadata')
    m['line'] = line
    return m


def recover_uncertain(path, *, prefix_len=0, prefix_sha256=None):
    """EXPLICIT operator recovery. Positive proof or nothing: returns 'ABSENT' or 'LANDED' only when a VALID intent marker is proven
    against the file, otherwise raises LedgerDegraded and changes NOTHING (marker and ledger bytes stay for operator inspection).
    An invalid / unreadable / incomplete marker is never evidence of anything.
    ABSENT: chain ends at the marker's old seq (seq-1), old head, and old offset (end of the last complete line == old_offset); any
            trailing bytes must be an EXACT PREFIX of the intended line carried in the marker (shorter than line_len) and are quarantined (write-all + fsync) before truncation.
    LANDED: no trailing bytes; the last envelope is exactly seq with prev == old_head, hash == head, ts == marker ts, occupies exactly
            line_len bytes starting at old_offset and its bytes hash to line_sha256.
    The resolved marker is kept as evidence (`.uncertain.resolved.<ns>`)."""
    mpath = _marker_path(path)
    fd = os.open(path, os.O_RDWR | os.O_CLOEXEC)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            mfd = os.open(mpath, os.O_RDONLY | os.O_CLOEXEC)
        except FileNotFoundError:
            raise LedgerDegraded('no uncertain-write marker for this ledger') from None
        try:
            msize = os.fstat(mfd).st_size
            if msize > MARKER_MAX_BYTES:               # checked BEFORE reading: never allocate an arbitrarily large file
                raise LedgerDegraded('uncertain marker invalid (size %d > %d): kept untouched for operator inspection' % (msize, MARKER_MAX_BYTES))
            raw = _pread_all(mfd, 0, msize)
        finally:
            os.close(mfd)
        m = _read_marker(raw, prefix_len)
        data = _pread_all(fd, 0, os.fstat(fd).st_size)
        _check_prefix(data, prefix_len, prefix_sha256)
        st = lv.State(_genesis(prefix_len, prefix_sha256))
        body = data[prefix_len:]
        used, tail = _consume(st, body)
        end_offset = prefix_len + used
        if st.seq == m['seq'] - 1 and st.head == m['old_head'] and end_offset == m['old_offset'] and len(tail) < m['line_len'] and m['line'][:len(tail)] == tail:
            outcome = 'ABSENT'
        elif st.seq == m['seq'] and not tail and end_offset - m['line_len'] == m['old_offset'] and used >= m['line_len']:
            line = body[used - m['line_len']:used]
            try:
                env = lv.parse_line(line[:-1]) if line[-1:] == b'\n' else None
            except lv.LedgerRuleError:
                env = None
            if (env is None or line != m['line'] or hashlib.sha256(line).hexdigest() != m['line_sha256'] or env['seq'] != m['seq'] or env['prev'] != m['old_head']
                    or env['hash'] != st.head or env['ts'] != m['ts']):
                raise LedgerDegraded('last record does not match the intent marker: manual investigation required')
            outcome = 'LANDED'
        else:
            raise LedgerDegraded('file proves neither the old state nor the attempted record: manual investigation required')
        try:
            if outcome == 'ABSENT' and tail:
                _quarantine_bytes(path, st.seq, tail)
                os.ftruncate(fd, end_offset)
            os.fsync(fd)
        except OSError as e:
            raise LedgerDegraded('could not finalise recovery: %r' % (e,)) from None
        try:
            os.rename(mpath, '%s.resolved.%d' % (mpath, time.time_ns()))
            _fsync_dir(path)
        except OSError as e:
            raise LedgerDegraded('could not resolve the marker durably: %r' % (e,)) from None
        return outcome
    finally:
        os.close(fd)


class Ledger:
    def __init__(self, path, *, prefix_len=0, prefix_sha256=None, create=False):
        self.path, self._plen, self._psha = path, prefix_len, prefix_sha256
        existed = os.path.exists(path)
        self.fd = os.open(path, os.O_RDWR | os.O_CLOEXEC | (os.O_CREAT if create else 0), 0o600)
        try:
            if create and not existed:
                _fsync_dir(path)
            self._ino = os.fstat(self.fd).st_ino
            self._tl = threading.Lock()
            self.degraded = None
            self.state = lv.State(_genesis(prefix_len, prefix_sha256))
            self._offset = 0
            self.quarantined = []
            with self._locked():
                pass
        except BaseException:
            os.close(self.fd)
            raise

    def close(self):
        os.close(self.fd)

    # -- locking / sync -----------------------------------------------------------------------------------------------
    class _Lock:
        def __init__(self, led):
            self.led = led

        def __enter__(self):
            self.led._tl.acquire()
            try:
                fcntl.flock(self.led.fd, fcntl.LOCK_EX)
                self.led._sync()
            except BaseException:
                self.__exit__(None, None, None)
                raise
            return self.led

        def __exit__(self, *a):
            try:
                fcntl.flock(self.led.fd, fcntl.LOCK_UN)
            finally:
                self.led._tl.release()

    def _locked(self):
        return Ledger._Lock(self)

    def _degrade(self, why):
        self.degraded = why
        raise LedgerDegraded(why)

    def _sync(self):
        if self.degraded:
            raise LedgerDegraded(self.degraded)
        if os.path.exists(_marker_path(self.path)):
            self._degrade('uncertain append marker present: recover_uncertain() required')
        try:
            pst = os.stat(self.path)
        except FileNotFoundError:
            self._degrade('ledger file removed')
        st = os.fstat(self.fd)
        if pst.st_ino != st.st_ino or pst.st_dev != st.st_dev or st.st_ino != self._ino:
            self._degrade('ledger file replaced')
        if st.st_size < self._offset:
            self._degrade('ledger file shrank')
        data = _pread_all(self.fd, self._offset, st.st_size - self._offset)
        try:
            if self._offset == 0:
                _check_prefix(data, self._plen, self._psha)
                self._offset = self._plen
                data = data[self._plen:]
            used, tail = _consume(self.state, data)
        except LedgerDegraded as e:
            self._degrade(str(e))
        self._offset += used
        if tail:
            self._quarantine(tail)

    def _quarantine(self, tail):
        """Evidence first: the tail is fully written + fsynced to a quarantine file BEFORE the original is truncated."""
        try:
            qpath = _quarantine_bytes(self.path, self.state.seq, tail)
        except OSError as e:
            self._degrade('quarantine copy failed, original tail left untouched: %r' % (e,))
        try:
            os.ftruncate(self.fd, self._offset)
            os.fsync(self.fd)
        except OSError as e:
            self._degrade('truncate after quarantine failed: %r' % (e,))
        self.quarantined.append(qpath)

    # -- API ------------------------------------------------------------------------------------------------------------
    def identity(self):
        """Snapshot identity (seq, head) of what this handle has applied."""
        return self.state.seq, self.state.head

    def refresh(self):
        with self._locked():
            return self.identity()

    def _append_locked(self, rec, now):
        st = self.state
        ts = lv.fmt_ts(now)
        if st.last_ts is not None and now < st.last_ts:
            raise lv.LedgerRuleError('CLOCK_REGRESSION', 'timestamp goes backwards')
        apply = lv.prepare(st, now, rec)
        env = lv.make_envelope(st.seq + 1, st.head, ts, rec)
        line = lv.encode_line(env)            # raises RECORD_TOO_LARGE before anything is written: written == replayable
        old = self._offset
        info = {'seq': st.seq + 1, 'old_offset': old, 'old_head': st.head, 'line_len': len(line),
                'line_sha256': hashlib.sha256(line).hexdigest(),
                'line_b64': base64.b64encode(line).decode('ascii'), 'ts': ts}
        try:                                  # 1. durable intent BEFORE the first ledger byte; failure = the append does not start
            _create_intent(self.path, info)
        except BaseException as e:
            self.degraded = 'append not started: intent marker could not be made durable: %r' % (e,)
            raise LedgerDegraded(self.degraded) from None
        try:                                  # 2. the ledger line
            _write_all(self.fd, line, old)
            os.fsync(self.fd)
        except BaseException as e:
            try:                              # best-effort rollback; its success does NOT make the state certain (marker stays)
                os.ftruncate(self.fd, old)
                os.fsync(self.fd)
            except BaseException:
                pass
            self.degraded = 'uncertain append (write/fsync failed, marker kept): %r' % (e,)
            raise LedgerDegraded(self.degraded) from None
        apply()
        st.seq, st.head, st.last_ts = env['seq'], env['hash'], now
        self._offset = old + len(line)
        try:                                  # 3. durable, so the intent is resolved
            _resolve_intent(self.path)
        except BaseException as e:
            self.degraded = 'append committed durably but its marker could not be removed: %r; recover_uncertain() required' % (e,)
        return env

    def append(self, rec, now=None, expect_head=None):
        """Validate + durably append one record. Returns the envelope only AFTER fsync. Raises LedgerRuleError / HeadMoved / LedgerDegraded."""
        with self._locked():
            if expect_head is not None and self.state.head != expect_head:
                raise HeadMoved('ledger head changed')
            return self._append_locked(rec, now or utcnow())

    def expose(self, rec, now=None):
        """Exposure with coalescing. The full requested interval is validated (grant, op, symbol, lease, R2). Only the sub-intervals not
        yet exposed through this claim are written (one record each). ALL generated records (corr_ids, rules, size) are validated BEFORE
        the first one is written. Returns (head, [envelopes]); [] means already covered."""
        now = now or utcnow()
        with self._locked():
            st = self.state
            s, e = lv.parse_ts(rec.get('start')), lv.parse_ts(rec.get('end'))
            lv.prepare(st, now, rec)  # full validation first; no mutation
            parts, seen = [], set()
            for i, (a, b) in enumerate(lv.uncovered(st, rec['claim_id'], s, e)):
                part = dict(rec, start=lv.fmt_ts(a), end=lv.fmt_ts(b), corr_id=rec['corr_id'] if i == 0 else '%s-%d' % (rec['corr_id'], i))
                if part['corr_id'] in seen:
                    raise lv.LedgerRuleError('DUPLICATE_ID', 'generated corr_id repeats')
                seen.add(part['corr_id'])
                lv.prepare(st, now, part)                                      # raises DUPLICATE_ID / BAD_RECORD for this part
                lv.encode_line(lv.make_envelope(st.seq + 1 + i, st.head, lv.fmt_ts(now), part))   # size check
                parts.append(part)
            return self._expose_commit(parts, now)

    def _expose_commit(self, parts, now):
        out = [self._append_locked(p, now) for p in parts]
        return self.state.head, out
