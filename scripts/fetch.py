"""Download the ECB's cost-of-borrowing indicator for home loans, every euro area country, into archive/.
    python3 scripts/fetch.py        (standard library only)

One request to the ECB Data Portal API, dataset MIR, series MIR.M.<country>.B.A2C.AM.R.A.2250.EUR.N.
The API can take a minute to answer. Writes archive/mir-house-purchase.csv as downloaded and
archive/sources.json (URL, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://data-api.ecb.europa.eu/service/data/MIR/M..B.A2C.AM.R.A.2250.EUR.N?format=csvdata&detail=dataonly"
NAME = "mir-house-purchase.csv"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=150) as r:
            body = r.read()
        if not body.startswith(b"KEY,") or body.count(b"\n") < 5000:
            raise ValueError(f"not the expected CSV: {body[:200]!r}")
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)

(ARCHIVE / NAME).write_bytes(body)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": NAME, "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{NAME}: {len(body)} bytes")
