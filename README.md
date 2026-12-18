England finished 142,000 new homes in 2025, less than half the 353,000 of 1968. The biggest change is who builds them: councils finished 144,000 homes in 1968 and 2,000 in 2025. This dataset gives new homes started and completed each year by private builders, housing associations and councils since 1946, and the net change in England's housing stock since 2006-07, the measure behind the government's target of 1.5 million homes in this parliament.

## What stands out

- **The target needs 300,000 homes a year; England is adding about 200,000.** Net additional dwellings were 204,000 in 2025-26, down every year since 2021-22 and well below the peak of 249,000 in 2019-20.
- **Councils stopped building.** They built more than half of all new homes every year from 1947 to 1957, and 198,000 in 1953 alone; since 1993 they have never finished more than 3,000 in a year.
- **Private builders have slowed sharply.** They finished 104,000 homes in 2025, down from 145,000 in 2022 and the fewest since the slump of 2009 to 2014. Their starts fell to 76,000 in 2024, the second-lowest since records began in 1978, before recovering to 91,000 in 2025.
- **Housing associations built about a quarter of new homes in 2025** (36,000), up from about a sixth in the 2010s.

## Data

- `data/starts-and-completions.csv`: one row per calendar year, 1946 to 2025 (80 rows): homes started (from 1978) and completed, by private builders, housing associations and councils, and in total. Figures are rounded to the nearest 10, so parts and totals can differ by 10 or 20; for starts in 1981, 1986 and 2011 the source's parts differ from its total by more. MHCLG notes that from October 2005 to March 2007 a small number of starts and completions inspected by independent approved inspectors are missing.
- `data/net-additional-dwellings.csv`: one row per financial year (April to March), 2006-07 to 2025-26 (20 rows): new build completions, net conversions, net change of use, other gains, demolitions and the net additions total.

Two measures of new homes: the calendar-year completions come from building control inspections and are quicker but less complete; net additional dwellings come from councils' annual returns and are MHCLG's main measure of housing supply. Net additions run well above the calendar-year completions (204,000 in 2025-26 against 142,000 in 2025), mostly because the annual returns count more new builds (187,000), and partly because they add conversions and changes of use and subtract demolitions (a net 17,000). 2025 and 2025-26 are provisional. MHCLG notes that early years are less reliable and definitions may have changed.

## Source and licence

Ministry of Housing, Communities and Local Government: [Live tables on house building](https://www.gov.uk/government/statistical-data-sets/live-tables-on-house-building), Table 244 (published 17 December 2026); [Live tables on net supply of housing](https://www.gov.uk/government/statistical-data-sets/live-tables-on-net-supply-of-housing), Table 120 (published 26 November 2026). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Frozen snapshot, retrieved on 18 December 2026. MHCLG updates Table 244 every quarter and Table 120 every November. The source files are in `archive/` with their checksums in `datapackage.json`; `python3 scripts/build.py` rebuilds the CSVs from them.
