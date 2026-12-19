#!/usr/bin/env python3
"""exchange_info_snapshot.py - daily raw snapshot of Binance USD-M futures exchangeInfo (V3).

Purpose: Binance publishes only the CURRENT exchangeInfo, never its history. tickSize, stepSize, minNotional,
status, onboardDate and deliveryDate therefore exist only if we archive them. This script archives the FULL raw
response body unchanged, so fields we do not use today stay available later. A symbol that disappears between two
snapshots dates its delisting. Snapshots start on the day this runs; they cannot back-fill earlier dates.

Contract:
  INPUT : GET https://fapi.binance.com/fapi/v1/exchangeInfo (public, no API key)
  OUTPUT: <DATA_ROOT>/exchange_info/<YYYY-MM>/exchangeInfo_<YYYYMMDDTHHMMSSZ>.json.gz  (raw body, gzip)
          <DATA_ROOT>/exchange_info/index.jsonl  (one line per snapshot: sha256 of raw body, size, serverTime, n_symbols)
  Never overwrites or deletes a snapshot. Atomic write (tmp + rename). Exit code 1 if no valid snapshot was saved.
  Default: skips if a snapshot for the current UTC day already exists (use --force to add another).
"""
import argparse, gzip, hashlib, json, os, sys, time, urllib.request
from datetime import datetime, timezone

URL = "https://fapi.binance.com/fapi/v1/exchangeInfo"
OUT_DIR = os.environ.get("EXCHANGE_INFO_DIR", "<DATA_ROOT>/exchange_info")


def fetch(retries=4, timeout=30):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(URL, headers={"User-Agent": "pishadow-v3-exchangeinfo/1", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if r.status != 200:
                    raise RuntimeError("HTTP %s" % r.status)
                return r.read()
        except Exception as e:
            last = e
            time.sleep(5 * (i + 1))
    raise RuntimeError("fetch failed after %d tries: %s" % (retries, last))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="save even if a snapshot already exists for this UTC day")
    ap.add_argument("--out-dir", default=OUT_DIR)
    a = ap.parse_args()
    now = datetime.now(timezone.utc)
    month_dir = os.path.join(a.out_dir, now.strftime("%Y-%m"))
    os.makedirs(month_dir, exist_ok=True)
    day = now.strftime("%Y%m%d")
    if not a.force and any(n.startswith("exchangeInfo_" + day) and n.endswith(".json.gz") for n in os.listdir(month_dir)):
        print("SKIP: snapshot for %s already exists" % day)
        return 0
    body = fetch()
    data = json.loads(body)  # validation only; the stored bytes are the untouched response body
    syms = data.get("symbols")
    if not isinstance(syms, list) or len(syms) < 100 or "serverTime" not in data:
        print("ERROR: unexpected exchangeInfo payload (symbols=%s)" % (len(syms) if isinstance(syms, list) else None), file=sys.stderr)
        return 1
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    final = os.path.join(month_dir, "exchangeInfo_%s.json.gz" % stamp)
    tmp = final + ".tmp"
    with open(tmp, "wb") as f:
        f.write(gzip.compress(body, compresslevel=9, mtime=0))
        f.flush(); os.fsync(f.fileno())
    if os.path.exists(final):
        os.remove(tmp)
        print("ERROR: %s already exists" % final, file=sys.stderr)
        return 1
    os.replace(tmp, final)
    rec = {"saved_utc": stamp, "file": os.path.relpath(final, a.out_dir), "sha256_raw": hashlib.sha256(body).hexdigest(),
           "bytes_raw": len(body), "bytes_gz": os.path.getsize(final), "serverTime": data["serverTime"], "n_symbols": len(syms),
           "n_trading": sum(1 for s in syms if s.get("status") == "TRADING")}
    with open(os.path.join(a.out_dir, "index.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    print("OK", json.dumps(rec))
    return 0


if __name__ == "__main__":
    sys.exit(main())
