# Superstore Sales Dashboard

An interactive sales analytics dashboard built with Python, Streamlit, pandas, and Plotly. Explore a Superstore orders dataset, inspect data quality, compare sales and profit across business dimensions, apply filters, and download the matching records as CSV.

## Overview

The dashboard turns a CSV dataset into an interactive business performance view. It starts with sales, profit, loss, quantity, and average-value metrics, then lets users examine how results vary by category, sub-category, region, and customer segment. Region, segment, category, sub-category, and order-date controls update the records and summary analyses shown on the page.

This is a portfolio and learning project focused on data exploration and interactive reporting. The included data is analyzed locally by the app; no external API or database is required.

## Features

- **Business KPIs:** total sales, total profit, total loss, total quantity, average sales, and average profit
- **Dataset explorer:** preview the first or last rows, inspect columns and data types, view descriptive statistics, and inspect an individual row
- **Data quality checks:** summarize missing values and identify duplicate records
- **Sales breakdowns:** compare sales and profit by category, sub-category, region, and segment
- **Interactive filters:** filter records by region, segment, category, and sub-category
- **Date range analysis:** restrict results to an order date interval
- **Product and location rankings:** view the highest- and lowest-sales sub-categories and the top states by sales
- **Time trends:** compare monthly sales and profit in an interactive Plotly chart
- **CSV export:** download the filtered, date-restricted rows for further analysis

## Screenshot

![Superstore Sales Dashboard displaying sales KPIs and interactive analytics](screenshots/sales-dashboard.png)

## Dataset

The project includes `superstore_sales.csv`. The app reads this file at startup and parses `Order Date` for date filtering and monthly summaries. Its fields include order date, region, state, category, sub-category, segment, sales, profit, and quantity.

## Tech stack

- Python 3.10+
- Streamlit
- pandas
- Plotly Express

## Run locally

1. Clone the repository and open the project folder:

   ```bash
   git clone https://github.com/snahasishpaul7-design/superstore-sales-dashboard.git
   cd superstore-sales-dashboard
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL printed by Streamlit in your browser.

## Project structure

```text
superstore-sales-dashboard/
├── app.py                    # Streamlit dashboard and interactive controls
├── sales.py                  # Data loading, filtering, and analysis methods
├── superstore_sales.csv      # Included sales dataset
├── requirements.txt          # Python dependencies
├── screenshots/
│   └── sales-dashboard.png   # Dashboard screenshot
├── .gitignore
└── README.md
```

## How to explore

1. Start at the KPI summary for a high-level view of sales, profit, loss, volume, and averages.
2. Use the dataset explorer and data quality controls to inspect the source rows and check for missing or duplicated data.
3. Open the category, region, segment, and sub-category analyses to compare performance.
4. Set region, segment, category, sub-category, and order-date filters to focus on a slice of the data.
5. Review the filtered records and charts, then use **Download Filtered Data** to export the selected rows.

## Notes

- Keep `app.py`, `sales.py`, and `superstore_sales.csv` together in the same project directory when running the app.
- The dashboard reads the CSV from the project directory, so run `streamlit run app.py` from that directory.

## Author

Created as a hands-on project in Python data analysis and Streamlit dashboard development.
