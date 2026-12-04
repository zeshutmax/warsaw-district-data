"""Rebuild data/ from Hapstown's published city data (city-app/apps/web/public/data/warszawa).

    python3 build.py [path to that folder]

Writes CSVs only from figures the site itself shows, with the sources named in README.md.
"""
import csv, json, sys
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "city-app/apps/web/public/data/warszawa")
OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)
SITE = "https://warsaw.hapstown.com/en/districts/"

def load(name):
    return json.loads((SRC / name).read_text())

prices = load("prices.json")
stats = load("district-stats.json")
geo = {f["properties"]["id"]: f["properties"] for f in load("districts.geojson")["features"]}
names = {d["id"]: d["name"] for d in stats["districts"]}

def write(name, header, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

# 1. Flat prices by district (RCN, GUGiK)
rows = []
for did, p in sorted(prices["districts"].items(), key=lambda kv: -kv[1]["median_pln_m2"]):
    rows.append([did, names.get(did, did), p["median_pln_m2"], p["n"], p.get("median_pln_m2_primary"), p.get("n_primary"),
                 p.get("median_pln_m2_secondary"), p.get("n_secondary"), p.get("change_12m_pct"), f"{SITE}{did}/"])
c = prices["city"]
rows.append(["warszawa", "Warszawa (city)", c["median_pln_m2"], c["n"], c["median_pln_m2_primary"], c["n_primary"],
             c["median_pln_m2_secondary"], c["n_secondary"], c["change_12m_pct"], "https://warsaw.hapstown.com/en/prices/"])
write("flat-prices-by-district.csv",
      ["district_id", "district", "median_pln_m2", "sales", "median_pln_m2_new_build", "sales_new_build",
       "median_pln_m2_resale", "sales_resale", "change_12m_pct", "page"], rows)

# 2. Median price per calendar year (latest year partial)
rows = []
for did, p in [("warszawa", c)] + sorted(prices["districts"].items()):
    for year, y in sorted(p.get("yearly", {}).items()):
        rows.append([did, year, y["median_pln_m2"], y["n"]])
write("flat-prices-by-year.csv", ["district_id", "year", "median_pln_m2", "sales"], rows)

# 3. District facts and OSM counts
count_keys = list(stats["districts"][0]["counts"].keys())
score_keys = list(stats["districts"][0].get("scores", {}).keys())
rows = []
for d in stats["districts"]:
    g = geo.get(d["id"], {})
    rows.append([d["id"], d["name"], g.get("wikidata", ""), g.get("osm_id", ""), d["area_km2"], d["population"],
                 d["population_per_km2"], d.get("green_share", "")] + [d["counts"][k] for k in count_keys]
                + [round(d["scores"][k]) for k in score_keys])
write("districts.csv", ["district_id", "district", "wikidata", "osm_relation", "area_km2", "population", "population_per_km2",
                        "green_share"] + count_keys + [f"score_{k}" for k in score_keys], rows)

# 4. Neighbourhood (osiedle) to district
oss = sorted((f["properties"]["name"], f["properties"]["district"]) for f in load("osiedla.geojson")["features"])
write("neighbourhoods.csv", ["neighbourhood", "district_id", "district"], [[n, d, names.get(d, d)] for n, d in oss])

# 5. Boundaries (OSM), as published on the site (simplified)
import shutil
for name in ("districts.geojson", "neighbourhoods.geojson"):
    shutil.copyfile(SRC / ("osiedla.geojson" if name.startswith("neighbourhoods") else name), OUT / name)

meta = {"prices_retrieved": prices["retrieved"], "prices_window": prices["window"], "prices_filters": prices["filters"],
        "prices_unit": prices["unit"], "yearly_note": prices["yearly_note"], "district_notes": stats["notes"]}
(OUT / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
print("wrote", sorted(p.name for p in OUT.iterdir()))
