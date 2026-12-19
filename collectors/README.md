# collectors

## exchange_info_snapshot.py
Daily raw archive of Binance USD-M `exchangeInfo` (tickSize, stepSize, minNotional, status, onboardDate, deliveryDate and everything else the API returns).
Binance gives no history of these fields, so the archive starts on 2026-12-05 and cannot be back-filled.
- Output: `<DATA_ROOT>/exchange_info/<YYYY-MM>/exchangeInfo_<UTC>.json.gz` (raw response body, untouched) + `index.jsonl`.
- Schedule: system systemd timer `pishadow-v3-exchangeinfo.timer`, 00:10 UTC daily, `Persistent=true` (files in `systemd/`).
- Public endpoint, no API key. Never overwrites or deletes a snapshot.
- A symbol that disappears between two snapshots dates its delisting.
