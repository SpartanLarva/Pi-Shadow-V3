"""Strict JSON for the V3 ledger / broker API (Phase 1). PURE: no filesystem, no network.

Rejects: invalid UTF-8, BOM, duplicate keys, NaN/Infinity, any float, non-object top level, depth > MAX_DEPTH, size > max_bytes.
`parse_canonical` additionally requires the input to be byte-identical to its own canonical serialisation
(sorted keys, no whitespace, ASCII-escaped), so two different byte strings can never mean the same record.
"""
import json

MAX_DEPTH = 8


class StrictJSONError(ValueError):
    pass


def _pairs(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise StrictJSONError('duplicate key %r' % (k,))
        d[k] = v
    return d


def _bad_const(c):
    raise StrictJSONError('non-finite number %s' % c)


def _bad_float(s):
    raise StrictJSONError('float not allowed: %s' % s)


def _depth_ok(obj):
    stack = [(obj, 1)]
    while stack:
        o, d = stack.pop()
        if d > MAX_DEPTH:
            return False
        if isinstance(o, dict):
            stack.extend((v, d + 1) for v in o.values())
        elif isinstance(o, list):
            stack.extend((v, d + 1) for v in o)
    return True


def _strings_ok(obj):
    """Reject lone UTF-16 surrogates (keys and values): they are not valid Unicode text and cannot be encoded as UTF-8."""
    stack = [obj]
    while stack:
        o = stack.pop()
        if isinstance(o, str):
            try:
                o.encode('utf-8')
            except UnicodeEncodeError:
                return False
        elif isinstance(o, dict):
            for k, v in o.items():
                stack.append(k)
                stack.append(v)
        elif isinstance(o, list):
            stack.extend(o)
    return True


def parse(data, max_bytes=16384):
    if not isinstance(data, (bytes, bytearray)):
        raise StrictJSONError('input must be bytes')
    if len(data) > max_bytes:
        raise StrictJSONError('too large')
    try:
        text = bytes(data).decode('utf-8')
    except UnicodeDecodeError as e:
        raise StrictJSONError('invalid utf-8') from e
    if text.startswith('﻿'):
        raise StrictJSONError('BOM not allowed')
    try:
        obj = json.loads(text, object_pairs_hook=_pairs, parse_constant=_bad_const, parse_float=_bad_float)
    except StrictJSONError:
        raise
    except (ValueError, RecursionError) as e:
        raise StrictJSONError('invalid json: %s' % e.__class__.__name__) from e
    if not isinstance(obj, dict):
        raise StrictJSONError('top level must be an object')
    if not _depth_ok(obj):
        raise StrictJSONError('too deep')
    if not _strings_ok(obj):
        raise StrictJSONError('lone surrogate in string')
    return obj


def canonical(obj):
    if not _strings_ok(obj):
        raise StrictJSONError('lone surrogate in string')
    try:
        return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode('ascii')
    except (TypeError, ValueError, RecursionError) as e:
        raise StrictJSONError('not canonically serialisable: %s' % e.__class__.__name__) from e


def parse_canonical(data, max_bytes=16384):
    obj = parse(data, max_bytes)
    if canonical(obj) != bytes(data):
        raise StrictJSONError('not in canonical form')
    return obj
