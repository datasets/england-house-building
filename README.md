England finished 142,000 new homes in 2025, less than half the 353,000 of 1968. The biggest change is who builds them: councils finished 144,000 homes in 1968 and 2,000 in 2025. This dataset gives new homes started and completed each year by private builders, housing associations and councils since 1946, and the net change in England's housing stock since 2006-07, the measure behind the government's target of 1.5 million homes in this parliament.

## What stands out

- **The target needs 300,000 homes a year; England is adding about 200,000.** Net additional dwellings were 204,000 in 2025-26, down every year since 2021-22 and well below the peak of 249,000 in 2019-20.
- **Councils stopped building.** They built more than half of all new homes every year from 1947 to 1957, and 198,000 in 1953 alone; since 1993 they have never finished more than 3,000 in a year.
- **Private builders have slowed sharply.** They finished 104,000 homes in 2025, down from 145,000 in 2022 and the fewest since the slump of 2009 to 2014. Starts fell to 109,000 in 2024, the fourth-lowest since records began in 1978 (the low was 86,000 in 2009).
- **Housing associations now build a quarter of new homes**, about 36,000 a year.

## Data

- `data/starts-and-completions.csv`: one row per calendar year, 1946 to 2025 (80 rows): homes started (from 1978) and completed, by private builders, housing associations and councils, and in total. Figures are rounded to the nearest 10; in a few years (starts in 1981, 1986 and 2011) the parts don't add exactly to the total in the source.
- `data/net-additional-dwellings.csv`: one row per financial year (April to March), 2006-07 to 2025-26 (20 rows): new build completions, net conversions, net change of use, other gains, demolitions and the net additions total.

Two measures of new homes: the calendar-year completions come from building control inspections and are quicker but less complete; net additional dwellings come from councils' annual returns and are MHCLG's main measure of housing supply. Net additions count new builds plus conversions and changes of use, minus demolitions, so they run higher than completions (204,000 against 142,000). 2025 and 2025-26 are provisional. MHCLG notes that early years are less reliable and definitions may have changed.

## Source and licence

Ministry of Housing, Communities and Local Government: [Live tables on house building](https://www.gov.uk/government/statistical-data-sets/live-tables-on-house-building), Table 244 (published 17 December 2026); [Live tables on net supply of housing](https://www.gov.uk/government/statistical-data-sets/live-tables-on-net-supply-of-housing), Table 120 (published 26 November 2026). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Frozen snapshot, retrieved on 18 December 2026. MHCLG updates Table 244 every quarter and Table 120 every November. The source files are in `archive/` with their checksums in `datapackage.json`; `python3 scripts/build.py` rebuilds the CSVs from them.
