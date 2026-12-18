"""Build England house building tables from two MHCLG live tables in archive/.

archive/LiveTable244.ods  Table 244: permanent dwellings started and completed,
                          by tenure, England, calendar years from 1946
    -> data/starts-and-completions.csv
archive/LiveTable120.ods  Table 120: components of net housing supply, England,
                          financial years from 2006-07 (unrounded sheet)
    -> data/net-additional-dwellings.csv

Standard library only (ODS is a zip of XML). Run: python3 scripts/build.py
"""
import csv
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
TEXT_P = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}p"


def sheet(path, name):
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    for t in root.iter(T + "table"):
        if t.get(T + "name") != name:
            continue
        rows = []
        for r in t.iter(T + "table-row"):
            cells = []
            for c in r:
                if c.tag not in (T + "table-cell", T + "covered-table-cell"):
                    continue
                v = c.get(O + "value")
                if v is None:
                    v = "\n".join("".join(p.itertext()) for p in c.findall(TEXT_P))
                cells.extend([v] * min(int(c.get(T + "number-columns-repeated", "1")), 50))
            while cells and cells[-1] == "":
                cells.pop()
            if cells:
                rows.append(cells)
        return rows
    raise SystemExit(f"sheet {name} not found in {path}")


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def starts_and_completions():
    rows = sheet(ROOT / "archive" / "LiveTable244.ods", "LT_244")
    head = rows[[i for i, r in enumerate(rows) if r[0] == "Calendar year"][0]]
    expect = ["Calendar year", "Private Enterprise Starts", "Housing Association Starts", "Local Authority Starts", "All Starts",
              "Private Enterprise Completions", "Housing Association Completions", "Local Authority Completions", "All Completions"]
    assert head[:9] == expect, head
    out = []
    for r in rows:
        if not re.fullmatch(r"\d{4}", r[0]):
            continue
        r = r + [""] * (10 - len(r))
        vals = [str(int(float(v))) if v not in ("", "..") else "" for v in r[1:9]]
        note = r[9]
        status = "provisional" if "[p]" in note else "revised" if "[r]" in note else ""
        out.append([r[0]] + vals + [status])
        # Parts should add up to the totals (to rounding: figures are to the
        # nearest 10). Report, don't fix: a few early years in the source don't.
        for a, b in ((0, 4), (4, 8)):
            parts = [int(x) for x in vals[a:b - 1] if x]
            if vals[b - 1] and len(parts) == 3 and abs(sum(parts) - int(vals[b - 1])) > 20:
                print(f"note: {r[0]} {'starts' if a == 0 else 'completions'}: parts {sum(parts)} vs total {vals[b - 1]}")
    assert out[0][0] == "1946" and len(out) >= 80, (out[0][0], len(out))
    write("starts-and-completions.csv",
          ["year", "private_starts", "housing_association_starts", "local_authority_starts", "all_starts",
           "private_completions", "housing_association_completions", "local_authority_completions", "all_completions", "status"],
          out)
    return out


def net_additions():
    rows = sheet(ROOT / "archive" / "LiveTable120.ods", "LT120_unrounded")
    head = rows[[i for i, r in enumerate(rows) if r[0] == "Components of net housing supply"][0]]
    years = [h for h in head[1:] if re.match(r"\d{4}-\d{2}", h)]
    want = {
        "New build completions": "new_build_completions",
        "Net conversions": "net_conversions",
        "Net change of use": "net_change_of_use",
        "Net other gains": "net_other_gains",
        "Demolitions": "demolitions",
        "Census adjustments": "census_adjustment",
        "Total net additional dwellings": "net_additional_dwellings",
    }
    got = {}
    for r in rows:
        if r[0] in want:
            got[want[r[0]]] = r[1:1 + len(years)]
    assert set(got) == set(want.values()), set(want.values()) - set(got)
    out = []
    for i, y in enumerate(years):
        fy = y[:7]
        vals = [got[k][i] for k in want.values()]
        vals = ["" if v.startswith("[") else str(int(float(v))) for v in vals]
        status = "provisional" if "[p]" in y else "revised" if "[r]" in y else ""
        # Net additions = new build + conversions + change of use + other gains - demolitions (+ census adjustment).
        n = [int(v) if v else 0 for v in vals]
        gap = n[0] + n[1] + n[2] + n[3] - n[4] + n[5] - n[6]
        if abs(gap) > 2:
            print(f"note: {fy} components differ from the total by {gap}")
        out.append([fy, int(fy[:4]) + 1] + vals + [status])
    write("net-additional-dwellings.csv",
          ["financial_year", "year_ending_march"] + list(want.values()) + ["status"], out)
    return out


if __name__ == "__main__":
    a, b = starts_and_completions(), net_additions()
    print(f"starts and completions: {len(a)} rows ({a[0][0]}-{a[-1][0]}); net additions: {len(b)} rows ({b[0][0]} to {b[-1][0]})")
