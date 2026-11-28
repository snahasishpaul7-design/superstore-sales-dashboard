# Superstore Sales Dashboard

An interactive sales analytics dashboard built with Python, Streamlit, pandas, and Plotly. Explore a Superstore orders dataset, inspect data quality, compare sales and profit across business dimensions, apply filters, and download matching records as CSV.

## Project overview

This dashboard turns a CSV dataset into an interactive business performance view. It opens with sales, profit, loss, quantity, and average-value KPIs, then lets users examine performance by category, sub-category, region, and customer segment. Region, segment, category, sub-category, and order-date controls update the results and analysis shown on the page.

The project demonstrates a practical Python data workflow: load and prepare tabular data with pandas, calculate grouped metrics, and present the results in an interactive Streamlit app with Plotly charts. The included dataset is read locally; no external API or database is required.

## Project demo

Watch the 22-second dashboard walkthrough: [Play the Superstore Sales Dashboard demo](media/superstore-sales-dashboard-demo.mp4).

## Dashboard screenshots

### Sales and profit KPIs

A quick overview of total sales, profit, loss, quantity sold, and averages.

![Dashboard KPI summary](screenshots/dashboard-kpis.png)

### Region performance

Compare sales and profit across the four regions.

![Region-wise sales and profit comparison](screenshots/region-sales-profit.png)

### Sub-category performance

Explore sales and profit across product sub-categories.

![Sub-category sales and profit chart](screenshots/subcategory-sales-profit.png)

### Monthly trend

Compare monthly sales and profit over time.

![Monthly sales and profit trend](screenshots/monthly-sales-trend.png)

## Features

- **Business KPIs:** total sales, total profit, total loss, total quantity, average sales, and average profit
- **Dataset explorer:** preview the first or last rows, inspect columns and data types, view descriptive statistics, and inspect an individual row
- **Data quality checks:** summarize missing values and identify duplicate records
- **Sales breakdowns:** compare sales and profit by category, sub-category, region, and segment
- **Interactive filters:** filter records by region, segment, category, and sub-category
- **Date range analysis:** restrict results to an order-date interval
- **Rankings:** view highest- and lowest-sales sub-categories and the top states by sales
- **Time trends:** compare monthly sales and profit in an interactive Plotly chart
- **CSV export:** download the filtered, date-restricted rows for further analysis

## Dataset

The project includes `superstore_sales.csv`, which the app reads at startup and parses for date filtering and monthly summaries. It contains 9,994 order rows and fields for order date, region, state, category, sub-category, segment, sales, profit, and quantity.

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

4. Start the dashboard from the project directory:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL printed by Streamlit in your browser.

## Project structure

```text
superstore-sales-dashboard/
├── app.py                              # Streamlit dashboard and interactive controls
├── sales.py                            # Data loading, filtering, and analysis methods
├── superstore_sales.csv                # Included sales dataset
├── requirements.txt                    # Python dependencies
├── screenshots/
│   ├── dashboard-kpis.png              # KPI summary
│   ├── region-sales-profit.png         # Regional comparison
│   ├── subcategory-sales-profit.png    # Sub-category chart
│   └── monthly-sales-trend.png         # Monthly trend chart
├── .gitignore
└── README.md
```

## How to explore

1. Start with the KPI summary for an overview of sales, profit, loss, volume, and averages.
2. Use the dataset explorer and data quality controls to inspect the source rows and check for missing or duplicated data.
3. Open the category, region, segment, and sub-category analyses to compare performance.
4. Set region, segment, category, sub-category, and order-date filters to focus on a subset of the records.
5. Review the filtered results and charts, then use **Download Filtered Data** to export the selected rows.

## Notes

- Keep `app.py`, `sales.py`, and `superstore_sales.csv` together in the project directory when running the app.
- The dashboard reads the CSV from the project directory, so run `streamlit run app.py` from that directory.

## Author

Created as a hands-on project in Python data analysis and Streamlit dashboard development.

