"""Build data/*.csv from archive/mir-house-purchase.csv (European Central Bank, dataset MIR).
    python3 scripts/build.py        (standard library only)

monthly.csv: one row per country and month. wide.csv: one row per month, one column per country.
latest.csv: one row per country with its newest rate, the rate a year before and its record low and high.
Rates are copied exactly as published. A month the ECB leaves out or blank stays blank, and is reported.
Stops if columns or series change, a month repeats, a country drops out or an unknown one appears, the
euro area average has a gap, or that average falls outside the range of the countries in it.
"""
import csv, pathlib, re
from decimal import Decimal

ROOT = pathlib.Path(__file__).resolve().parent.parent
COLUMNS = ("KEY,FREQ,REF_AREA,BS_REP_SECTOR,BS_ITEM,MATURITY_NOT_IRATE,DATA_TYPE_MIR,AMOUNT_CAT,"
           "BS_COUNT_SECTOR,CURRENCY_TRANS,IR_BUS_COV,TIME_PERIOD,OBS_VALUE").split(",")
EA = "U2"
# ECB area code: name, year the euro was adopted, first month of the series
# (a new member needs a line here and a column in datapackage.json)
AREAS = {
    "U2": ("Euro area", 1999, "2003-01"), "AT": ("Austria", 1999, "2003-01"), "BE": ("Belgium", 1999, "2003-01"),
    "BG": ("Bulgaria", 2026, "2026-01"), "HR": ("Croatia", 2023, "2023-01"), "CY": ("Cyprus", 2008, "2008-01"),
    "EE": ("Estonia", 2011, "2005-01"), "FI": ("Finland", 1999, "2003-01"), "FR": ("France", 1999, "2003-01"),
    "DE": ("Germany", 1999, "2003-01"), "GR": ("Greece", 2001, "2003-01"), "IE": ("Ireland", 1999, "2003-01"),
    "IT": ("Italy", 1999, "2003-01"), "LV": ("Latvia", 2014, "2014-01"), "LT": ("Lithuania", 2015, "2015-01"),
    "LU": ("Luxembourg", 1999, "2003-01"), "MT": ("Malta", 2008, "2008-01"), "NL": ("Netherlands", 1999, "2003-01"),
    "PT": ("Portugal", 1999, "2003-01"), "SK": ("Slovakia", 2009, "2008-01"), "SI": ("Slovenia", 2007, "2003-01"),
    "ES": ("Spain", 1999, "2003-01"),
}


def stop(msg):
    raise SystemExit(f"build: {msg}")


def back(month, n):
    k = int(month[:4]) * 12 + int(month[5:]) - 1 - n
    return f"{k // 12}-{k % 12 + 1:02d}"


rates = {a: {} for a in AREAS}
with open(ROOT / "archive" / "mir-house-purchase.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    if reader.fieldnames != COLUMNS:
        stop(f"columns changed: {reader.fieldnames}")
    for r in reader:
        area, month, value = r["REF_AREA"], r["TIME_PERIOD"], r["OBS_VALUE"].strip()
        if area not in AREAS:
            stop(f"unknown area {area}: add it to AREAS and to datapackage.json")
        if r["KEY"] != f"MIR.M.{area}.B.A2C.AM.R.A.2250.EUR.N" or not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", month):
            stop(f"unexpected series or month: {r['KEY']} {month}")
        if month in rates[area]:
            stop(f"{area} {month} appears twice")
        value = "" if value in ("", "NaN") else value
        if value and not Decimal("0") < Decimal(value) < Decimal("20"):
            stop(f"{area} {month}: implausible rate {value}")
        rates[area][month] = value

last = max(m for m, v in rates[EA].items() if v)
months = []
m = "2003-01"
while m <= last:
    months.append(m)
    m = back(m, -1)
for area, (name, _, first) in AREAS.items():
    if not rates[area] or min(rates[area]) != first:
        stop(f"{name}: series missing or no longer starts in {first}")
    if max(rates[area]) > last:
        stop(f"{name} runs past the euro area average ({last})")
    for m in months:
        if m >= first and not rates[area].get(m):
            if area == EA:
                stop(f"euro area average missing for {m}")
            rates[area][m] = ""
            print(f"note: no figure for {name} in {m}; left blank")
for m in months:
    values = [Decimal(rates[a][m]) for a in AREAS if a != EA and rates[a].get(m)]
    if len(values) < 10 or not min(values) <= Decimal(rates[EA][m]) <= max(values):
        stop(f"{m}: euro area average {rates[EA][m]} does not fit its {len(values)} countries")


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


(ROOT / "data").mkdir(exist_ok=True)
write("monthly.csv", ["month", "country", "country_code", "rate"],
      [[m, AREAS[a][0], a, rates[a][m]] for m in months for a in AREAS if m in rates[a]])
write("wide.csv", ["month"] + [AREAS[a][0].lower().replace(" ", "_") for a in AREAS],
      [[m] + [rates[a].get(m, "") for a in AREAS] for m in months])
rows = []
for a, (name, joined, first) in AREAS.items():
    known = {m: Decimal(v) for m, v in sorted(rates[a].items()) if v}
    new, lo, hi = max(known), min(known, key=known.get), max(known, key=known.get)
    rows.append([name, a, joined, first, new, rates[a][new], rates[a].get(back(new, 12), ""),
                 rates[a][lo], lo, rates[a][hi], hi])
write("latest.csv", ["country", "country_code", "euro_since", "first_month", "latest_month", "rate",
                     "rate_year_earlier", "lowest_rate", "lowest_month", "highest_rate", "highest_month"], rows)
print(f"latest month {last}")
