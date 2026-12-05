# Sales Data Analytics & Business Intelligence Portfolio

An end-to-end portfolio practice project using **Python, Pandas, Excel, and Power BI**.

> **Dataset note:** All records are synthetic and created for learning/portfolio demonstration. They are not real customer or company records.

## Project goals
- Inspect and clean sales transaction data.
- Handle missing values and inconsistent text.
- Investigate duplicate order IDs.
- Calculate sales KPIs and analyze monthly, regional, and product performance.
- Prepare a cleaned dataset and analysis tables for a Power BI dashboard.

## Repository files
| File | Description |
|---|---|
| `sales_raw_dataset.csv` | Original synthetic dataset with intentional quality issues |
| `sales_cleaned_dataset.csv` | Cleaned dataset for analysis and Power BI |
| `sales_analysis.py` | Reproducible Python cleaning and analysis script |
| `sales_analytics_portfolio.xlsx` | Workbook containing raw data, cleaned data, KPI summary, and analysis sheets |
| `POWER_BI_BUILD_GUIDE.md` | Step-by-step Power BI dashboard instructions and DAX measures |
| `requirements.txt` | Python dependencies |

## Run the Python analysis
1. Install Python 3.10 or newer.
2. Download/clone this repository.
3. Open a terminal in the repository folder.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run:

   ```bash
   python sales_analysis.py
   ```

The script writes `sales_cleaned_dataset.csv` and chart images to the working directory.

## Build the Power BI dashboard
Open Power BI Desktop and import `sales_cleaned_dataset.csv` using **Get Data → Text/CSV**.

Create these measures (assuming the imported table is named `Sales`):

```DAX
Total Sales = SUM(Sales[Sales])
Total Orders = DISTINCTCOUNT(Sales[Order_ID])
Units Sold = SUM(Sales[Quantity])
Average Order Value = DIVIDE([Total Sales], [Total Orders])
Estimated Profit = SUM(Sales[Profit_Estimate])
```

Recommended visuals:
- KPI cards: Total Sales, Total Orders, Units Sold, Average Order Value
- Line chart: Month by Total Sales
- Bar chart: Region by Total Sales
- Column chart: Product by Total Sales
- Donut chart: Category by Total Sales
- Slicers: Region, Category, Payment_Mode, Order_Date

See `POWER_BI_BUILD_GUIDE.md` for more details.

## Data-cleaning decisions and limitations
- Text fields are trimmed and selected labels are standardized.
- Missing city values are labeled `Unknown`.
- Missing quantities are filled using the dataset median.
- Missing discounts are treated as zero.
- Duplicate `Order_ID` values are reduced to one record (first occurrence). In a real client project, confirm duplicate-handling rules before deleting records.
- `Profit_Estimate` uses an **assumed 18% margin**. It is not actual profit and should not be represented as verified business profit.

## Portfolio summary
Built an end-to-end sales analytics workflow using Python and Pandas: inspected data quality, handled missing values, standardized text, investigated duplicate order IDs, recalculated sales, and prepared KPI/trend summaries and a Power BI dashboard plan.

## Suggested GitHub repository description
`End-to-end sales analytics portfolio project using Python, Pandas, Excel and Power BI.`
