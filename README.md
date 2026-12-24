# Lap-Time Performance and Tyre Characteristics in Formula One Racing

This repository contains the code, data files and figures for a study of lap-time performance and tyre characteristics during the 2023 Italian Grand Prix at Monza.

**Research context:** The study was presented at *Frontiers in Science, Technology, and Sustainable Innovation* by the Department of Mechanical Engineering, The National Institute of Engineering (NIE), Mysuru. Faculty guide: Dr. Latha B M.

## Project attribution

This is a personal portfolio copy of a collaborative team project. The research, analysis and original project materials were developed collaboratively; this upload does not claim sole authorship. Credit belongs to the original project team and its contributors. Uploaded to this account by Anany Pratap for portfolio and learning purposes.

## What the study investigates

The analysis uses 948 valid laps from the 2023 Italian Grand Prix. It explores the relationship between tyre age and lap time, tests supervised machine-learning models, identifies unusually slow laps, and uses clustering to group similar laps.

The supplied analysis reports that a straight-line fit over all 948 laps gives a slope of −0.077 seconds per tyre-age lap. After excluding unusual laps, the clean-lap slope is +0.014 seconds per lap. The difference illustrates how pit-out and other unusual laps can distort a simple tyre-age relationship.

The project compares Linear Regression, Decision Tree and Random Forest regression models, uses a Random Forest classifier to identify slow laps, and applies K-means clustering to explore groups of similar laps. Evaluation holds out complete drivers rather than randomly splitting individual laps.

## Repository structure

```
data/
  raw/
    monza_2023_laps.csv
    monza_2023_stints.csv
    monza_2023_weather.csv
  monza_laps.csv
build_table.py
analysis.py
figures/
requirements.txt
LICENSE
```

## Data source

The data were obtained from the [OpenF1 API](https://openf1.org), an unofficial, community-run source of Formula One timing data. Race session: 2023 Italian Grand Prix; `meeting_key = 1218`, `session_key = 9157`.

Source endpoints:
- https://api.openf1.org/v1/laps?session_key=9157
- https://api.openf1.org/v1/stints?session_key=9157
- https://api.openf1.org/v1/weather?session_key=9157

This project is not affiliated with Formula One or any of its companies.

## Reproducing the analysis

Python 3.9 or later is required.

```bash
pip install -r requirements.txt
python build_table.py
python analysis.py
```

To run the optional stability analysis:

```bash
python analysis.py --stability
```

The scripts generate the figures in `figures/` and print the analysis results.

## Licensing and data reuse

The MIT licence in this repository applies to the code as provided in the LICENSE file. The data were obtained from OpenF1 and are not independently relicensed here. Consult OpenF1's current terms before reusing or redistributing the data.