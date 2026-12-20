"""V3 global observation territory -- the sole membership authority (DL-018, DL-019).

get_observation_territory() returns an immutable frozenset of canonical BASEUSDT symbols read from data_contract/observation_territory_v1.json.
Membership only: classes, family_v1 and status never decide membership. Nothing here touches market data or the filesystem outside that manifest.

Integrity: the manifest must (a) parse strictly (no duplicate keys, no NaN), (b) declare format BASEUSDT, sorted unique symbols, (c) carry a
symbols_sha256 that matches its own symbols, and (d) match PINNED_SYMBOLS_SHA256 below. Any mismatch raises TerritoryError; there is no fallback
to a directory listing or any other source. Changing membership means a new versioned manifest, a Decision Log entry and a new pin.

canonicalize() is the ONE place where a symbol spelling is interpreted. The legacy spelling BASE_USDT (used inside quote files) is accepted only
when allow_legacy=True and is mapped to BASEUSDT; everything else that is not a canonical symbol is rejected, never repaired."""
import hashlib, json, os

MANIFEST_NAME = 'observation_territory_v1.json'
PINNED_SYMBOLS_SHA256 = '18f563d47cea424247c76f37ef38f83360c387bc32868501455d1f56f68f7b84'
SUFFIX = 'USDT'


class TerritoryError(RuntimeError):
    """Manifest missing/corrupt, or a symbol spelling/membership problem."""


def _no_dupes(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise TerritoryError('duplicate key %r in manifest' % (k,))
        d[k] = v
    return d


def _bad_const(c):
    raise TerritoryError('non-finite number %s in manifest' % c)


def canonicalize(symbol, allow_legacy=False):
    """Return the canonical BASEUSDT spelling or raise TerritoryError.
    Canonical: non-empty str, no whitespace, no '_' or '/', ends with USDT with a non-empty base.
    Legacy (only if allow_legacy): exactly BASE_USDT with a non-empty base that contains no '_' or '/'. Anything else is rejected."""
    if not isinstance(symbol, str):
        raise TerritoryError('symbol must be str, got %s' % type(symbol).__name__)
    if not symbol or symbol != symbol.strip() or any(c.isspace() for c in symbol) or '/' in symbol:
        raise TerritoryError('malformed symbol %r' % (symbol,))
    if '_' in symbol:
        base, sep, quote = symbol.rpartition('_')
        if allow_legacy and quote == SUFFIX and base and '_' not in base:
            return base + SUFFIX
        raise TerritoryError('unsupported symbol spelling %r%s' % (symbol, '' if allow_legacy else ' (legacy BASE_USDT is not accepted here)'))
    if not symbol.endswith(SUFFIX) or len(symbol) == len(SUFFIX):
        raise TerritoryError('malformed symbol %r (expected BASEUSDT)' % (symbol,))
    return symbol


def _symbols_sha256(symbols):
    return hashlib.sha256(('\n'.join(symbols) + '\n').encode('utf8')).hexdigest()


def _load(path):
    try:
        raw = open(path, 'rb').read()
    except OSError as e:
        raise TerritoryError('territory manifest unreadable: %s' % e.__class__.__name__)
    try:
        m = json.loads(raw.decode('utf8'), object_pairs_hook=_no_dupes, parse_constant=_bad_const)
    except (UnicodeDecodeError, ValueError) as e:
        if isinstance(e, TerritoryError):
            raise
        raise TerritoryError('territory manifest is not valid UTF-8 JSON')
    if not isinstance(m, dict) or not isinstance(m.get('symbols'), list):
        raise TerritoryError('territory manifest has no symbols list')
    syms = m['symbols']
    if m.get('symbol_format') != 'BASEUSDT':
        raise TerritoryError('territory manifest symbol_format must be BASEUSDT')
    for s in syms:
        if canonicalize(s) != s:
            raise TerritoryError('manifest symbol %r is not canonical' % (s,))
    if syms != sorted(syms) or len(set(syms)) != len(syms):
        raise TerritoryError('manifest symbols must be sorted and unique')
    if not syms or m.get('symbol_count') != len(syms):
        raise TerritoryError('manifest symbol_count does not match symbols')
    h = _symbols_sha256(syms)
    if m.get('symbols_sha256') != h:
        raise TerritoryError('manifest symbols_sha256 does not match its symbols')
    if h != PINNED_SYMBOLS_SHA256:
        raise TerritoryError('manifest membership differs from the pinned reviewed membership')
    return frozenset(syms)


_CACHE = None


def get_observation_territory():
    """The sole V3 observation-territory authority: an immutable frozenset of canonical BASEUSDT symbols."""
    global _CACHE
    if _CACHE is None:
        _CACHE = _load(os.path.join(os.path.dirname(os.path.abspath(__file__)), MANIFEST_NAME))
    return _CACHE


def require_in_territory(symbols):
    """symbols: iterable of CANONICAL symbols. Raises TerritoryError naming every symbol outside the territory; returns the frozenset checked.
    Never intersects, never drops."""
    t = get_observation_territory()
    s = frozenset(symbols)
    out = sorted(s - t)
    if out:
        raise TerritoryError('symbols outside the V3 observation territory: %s' % (out[:10] + ['...'] if len(out) > 10 else out))
    return s
