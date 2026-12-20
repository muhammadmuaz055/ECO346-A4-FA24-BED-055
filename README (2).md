# ECO346 Assignment 4 (Fall 2026): Food insecurity across Pakistan's districts

**Name:** _your name_  **Reg. no.:** FA24-BED-055  **Section:** A
**Language:** Python  **Focus district:** dist_code 223 (55th row of `pslm2019_district_codes.csv`)

## How to reproduce
```bash
pip install -r requirements.txt
cd code
python q1_district_shares.py
python q2_classifications.py
python q3_province.py
python q4_focus_district.py
python q5_redesign.py
```
Data are read directly from the course repository. Figures are SVG files in `figures/`.

## Question 1: District shares and the join
**1.1** Table of shares and household counts: `figures/district_shares.csv`
**1.2** Map units receiving a value: _…_ | districts with fewer than 50 households: _…_

## Question 2: Two classifications
**2.1** Break values (upper bounds of the five classes):
- Quantile: _…_
- Fisher-Jenks: _…_

Figure: `figures/q2_quantile_vs_jenks.svg`

**2.2** Why the maps differ; which one to publish (max 80 words, your own words): _…_

## Question 3: Province against district
**3.1** Weighted provincial shares (%): KP _…_ | Punjab (incl. Islamabad) _…_ | Sindh _…_ | Balochistan _…_
**3.2** Figure: `figures/q3_province_vs_district.svg`
**3.3** What the province map hides; a district it misrepresents (max 80 words): _…_

## Question 4: Focus district
**4.1** Share: _…_ | households: _…_ | quantile class: _…_ | Fisher-Jenks class: _…_
**4.2** Is the estimate reliable enough to be coloured like the others? (max 80 words): _…_

## Question 5: Critique and redesign
**Three weaknesses of the quantile map (Chapter 7 checklist):**
1. _…_
2. _…_
3. _…_

Redesigned figure: `figures/q5_redesign_dotplot.svg`
What it shows that the original hides, and what it gives up (max 150 words): _…_
