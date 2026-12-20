# ECO346 Assignment 3 (Fall 2026): Solar power across the world

**Name:** _your name_  **Reg. no.:** FA24-BED-055  **Section:** A
**Language:** Python  **Focus country:** Dominican Republic (DOM), row 55 of `countries.csv`

## How to reproduce
```bash
pip install -r requirements.txt
cd code
python q1_join.py
python q2_projections.py
python q3_change.py        # set PALETTE_CHOICE at the top first (see the file)
python bonus_dorling.py
```
All data are read directly from the course repository. Figures are saved as SVG in `figures/`.

---

## Question 1: Joining data to a world map
**1.1** Countries left after filtering: _…_

**1.2** Map units receiving a value:

| Key | Units with a value (of 177) |
|---|---|
| ISO_A3 | _…_ |
| ISO_A3_EH | _…_ |
| ADM0_A3 | _…_ |

**1.3** Map units with no value (excluding Antarctica): _list them_
Data rows with no map unit: _count_
Explanation (max 80 words, your own words): _…_

**1.4** Focus country (DOM): 2023 value = _…_; has a map unit after the join: _yes/no_.

**1.5** Map: `figures/q1_solar_share_2023_equal_earth.svg`

## Question 2: Projections
**2.1** Continent share of total area (%):

| Continent | Web Mercator | Equal Earth |
|---|---|---|
| _fill from `figures/q2_continent_area_shares.csv`_ | | |

**2.2** Figure: `figures/q2_mercator_vs_equal_earth.svg`

**2.3** Which projection for a choropleth, and why (max 100 words, using your Africa and Europe numbers): _…_

## Question 3: Mapping change
**3.1** Countries on the map with a change: _…_ | countries with a fall: _…_ | largest increase: _country (value)_ | change for DOM: _…_

**3.2** Palette chosen: _diverging / sequential_. Figure: `figures/q3_solar_change_2013_2023.svg`

**3.3** Defence of the choice (max 80 words, using the counts): _…_

## Bonus
Figure: `figures/bonus_dorling_solar_2023.svg`
What it shows that the Question 1 map hides (max 80 words): _…_
