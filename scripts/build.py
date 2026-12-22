"""Build the Pacific Decadal Oscillation (PDO) index, monthly since 1854, from NOAA NCEI's ERSST v5 file.

Writes data/pdo-monthly.csv, data/pdo-annual.csv (yearly averages, complete years only) and data/pdo-runs.csv
(unbroken runs of positive or negative months). Standard library only. Run: python3 scripts/build.py
"""
import csv
import itertools
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.ncei.noaa.gov/pub/data/cmb/ersst/v5/index/ersst.v5.pdo.dat"
MISSING = 99.99


def write(name, header, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    lines = urllib.request.urlopen(req, timeout=60).read().decode("ascii").splitlines()
    assert "PDO" in lines[0] and lines[1].split() == ["Year", *"Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()], lines[:2]
    monthly = []  # (year, month, text value)
    for line in lines[2:]:
        parts = line.split()
        if not parts:
            continue
        assert len(parts) == 13, line
        for m, v in enumerate(parts[1:], 1):
            if float(v) < MISSING:
                assert -8 < float(v) < 8, line
                monthly.append((int(parts[0]), m, v))
    first, last = monthly[0], monthly[-1]
    assert first[:2] == (1854, 1)
    assert len(monthly) == (last[0] - 1854) * 12 + last[1], "a month is missing"
    write("pdo-monthly", ["date", "pdo"], [(f"{y}-{m:02d}-01", v) for y, m, v in monthly])
    annual = []
    for y, g in itertools.groupby(monthly, key=lambda r: r[0]):
        vals = [float(r[2]) for r in g]
        if len(vals) == 12:
            annual.append((y, f"{sum(vals) / 12:.2f}", sum(v < 0 for v in vals)))
    write("pdo-annual", ["year", "pdo_mean", "negative_months"], annual)
    runs = []
    for sign, g in itertools.groupby(monthly, key=lambda r: (float(r[2]) > 0) - (float(r[2]) < 0)):
        g = list(g)
        runs.append((f"{g[0][0]}-{g[0][1]:02d}-01", f"{g[-1][0]}-{g[-1][1]:02d}-01", len(g),
                     {1: "positive", -1: "negative", 0: "zero"}[sign]))
    write("pdo-runs", ["start", "end", "months", "sign"], runs)
    print(f"{len(monthly)} months to {last[0]}-{last[1]:02d}, {len(annual)} full years, {len(runs)} runs")


if __name__ == "__main__":
    main()
