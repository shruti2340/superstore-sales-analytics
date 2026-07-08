# Retail Sales Analytics: End-to-End Pipeline

An end-to-end data analytics project covering the full workflow: **data cleaning (Python) → business queries (SQL) → interactive dashboard (Power BI) → insights report**.

**Author:** Shruti Akolkar

## Business Question
Where is this retail business losing money, and why — despite strong overall revenue?

## Key Finding (see full report for details)
Furniture generates nearly as much revenue as Technology ($5.18M vs $5.98M) but only a **2.27% profit margin** vs Technology's **14.81%** — driven largely by high-cost Delivery Truck shipping and reactive discounting. Full analysis in [`reports/insights_report.md`](reports/insights_report.md).

## Project Structure
```
├── data/
│   ├── raw_superstore.csv          # Original source data
│   └── cleaned_superstore.csv      # Cleaned, feature-engineered dataset
├── notebooks/
│   ├── 01_clean_data.py            # Data cleaning & feature engineering
│   └── 02_build_sql_layer.py       # SQLite load + 9 business queries
├── sql/
│   └── superstore.db               # SQLite database
├── dashboard/
│   └── POWERBI_SETUP.md            # DAX measures + visual recommendations
├── reports/
│   ├── insights_report.md          # Business findings & recommendations
│   └── query_results/              # CSV output of each SQL query
└── README.md
```

## Tools & Skills Demonstrated
- **Python (pandas)**: missing value imputation, outlier flagging, feature engineering, date parsing
- **SQL (SQLite)**: aggregate queries, CASE-based binning, business-question-driven analysis
- **Power BI**: DAX measures, KPI dashboards (setup guide included; connect `cleaned_superstore.csv` to reproduce)
- **Business analysis**: translating raw data into actionable recommendations

## How to Reproduce
```bash
cd notebooks
python3 01_clean_data.py       # produces data/cleaned_superstore.csv
python3 02_build_sql_layer.py  # produces sql/superstore.db + reports/query_results/
```
Then open `data/cleaned_superstore.csv` in Power BI Desktop and follow `dashboard/POWERBI_SETUP.md`.

## Data Source
Superstore sales dataset (public retail dataset, 2009–2012, 8,399 orders).
