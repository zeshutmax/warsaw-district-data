# Warsaw district data

Flat prices, facts and neighbourhoods for Warsaw's 18 districts (dzielnice), as CSV. It's the data behind [Hapstown](https://warsaw.hapstown.com/en/), a free map and guide to Warsaw in five languages, published here so anyone can reuse it.

*Po polsku:* ceny mieszkań (mediana zł/m² z Rejestru Cen Nieruchomości), liczba mieszkańców, powierzchnia, liczby kawiarni, szkół, przystanków itd. oraz przypisanie 217 osiedli do 18 dzielnic Warszawy, w plikach CSV.

## Files

| File | What's in it | Source | Licence |
|---|---|---|---|
| [`data/flat-prices-by-district.csv`](data/flat-prices-by-district.csv) | Median transaction price per m² by district and for the city, new-build and resale apart, number of sales, change over 12 months | Rejestr Cen Nieruchomości (RCN), GUGiK | CC BY 4.0, credit GUGiK / RCN |
| [`data/flat-prices-by-year.csv`](data/flat-prices-by-year.csv) | Median price per m² per calendar year since 2022 (the latest year is partial) | RCN, GUGiK | CC BY 4.0, credit GUGiK / RCN |
| [`data/districts.csv`](data/districts.csv) | Area, population, density, green share, counts of cafés, restaurants, bars, shops, schools, playgrounds, stops and stations, and 0–100 scores (green, nightlife, food, transit, quiet, family, shopping) | OpenStreetMap; population from Wikidata | ODbL 1.0 |
| [`data/neighbourhoods.csv`](data/neighbourhoods.csv) | 217 neighbourhoods (osiedla) and the district each is in | OpenStreetMap | ODbL 1.0 |
| [`data/districts.geojson`](data/districts.geojson) | The 18 district boundaries (simplified), with OSM relation, Wikidata id and population | OpenStreetMap; population from Wikidata | ODbL 1.0 |
| [`data/neighbourhoods.geojson`](data/neighbourhoods.geojson) | The 217 neighbourhood boundaries (simplified), each with its district | OpenStreetMap | ODbL 1.0 |
| [`data/meta.json`](data/meta.json) | Retrieval date, the sales window, the filters and how each figure is counted | | |

## How the prices are counted

Residential units sold on the free market, full ownership, 10–400 m², 2,000–150,000 zł/m², duplicates removed. The price is the gross transaction price divided by usable floor area. The window is 5 Aug 2024 – 4 Aug 2026 (49,836 sales), fetched from the RCN WFS on 2 Nov 2026. A district needs at least 10 sales to get a figure. The full rules are in `meta.json`.

Headline: the city median is 15,761 zł/m², up 5.4% over 12 months. Żoliborz (22,173 zł/m²) is now dearer than Śródmieście (21,261 zł/m²).

## Use it

- Cite it as: *Hapstown, Warsaw district data (https://warsaw.hapstown.com), from GUGiK RCN and OpenStreetMap.*
- The same figures, with maps and charts: [district comparison](https://warsaw.hapstown.com/en/compare/), [flat prices](https://warsaw.hapstown.com/en/prices/), [which district am I in?](https://warsaw.hapstown.com/en/which-district/). Each district page has a card you can embed, and every source with its licence is listed on the [sources page](https://warsaw.hapstown.com/en/sources/).
- `python3 build.py <city data folder>` rebuilds `data/` from the site's published data. The data is refreshed when the site's is.

## Licence

Price tables: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The source data is free public data from GUGiK (Prawo geodezyjne i kartograficzne, art. 40a–40b); credit "GUGiK / RCN".
District counts, scores, neighbourhoods and both boundary files: derived from OpenStreetMap, © OpenStreetMap contributors, under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Population figures from Wikidata (CC0).
`build.py`: MIT.

Corrections and questions: open an issue, or write to hey@hapstown.com.
