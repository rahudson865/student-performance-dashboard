# Student Performance & Lifestyle Analytics Dashboard
**Reese (Reezy) Hudson**

An interactive Python/Dash dashboard exploring associations between daily activities, stress, and academic performance. Refactored from the original academic dashboard notebook.

## Features
- Executive overview with KPIs, GPA distribution, daily activity and stress summaries.
- Lifestyle analysis with selectable activity, binned means and sample sizes, scatterplots, correlations, and stress-group bubbles.
- Student segmentation with adjustable percentile cutoff and group comparisons.

## Findings
The supplied dataset has 2,000 records, eight fields, no missing values or duplicate rows, and mean GPA 3.116. Study hours correlate positively with GPA (r = 0.734); physical activity has a negative correlation (r = -0.341). Mean GPA is 3.262 in the high-stress group and 2.817 in the low-stress group. These are descriptive associations, not recommendations. Activity allocations are constrained to 24 hours per day. Provenance and redistribution rights are unverified.

![Activity hours](visualizations/daily_hours.png)
![Correlations](visualizations/gpa_correlations.png)
![Stress and GPA](visualizations/stress_gpa.png)

## Run locally
Use Python 3.10 or newer. Obtain the CSV as described in [data instructions](data/README.md).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python app.py
```
Open http://127.0.0.1:8050. The notebook can be opened in Jupyter. See [methodology](docs/methodology.md) and [data dictionary](docs/data_dictionary.md).

## Validation and limitations
Analysis functions and charts tested; browser rendering and independent notebook execution require local verification. No raw dataset is distributed. No causal or predictive claims are made.
