# Sales Analytics Portfolio Project

## Project objective
Clean a deliberately imperfect sales dataset, analyze business performance with Python, and build an interactive Power BI dashboard.

## Files
- `sales_raw_dataset.csv`: raw practice dataset (contains intentional data-quality issues).
- `sales_cleaned_dataset.csv`: cleaned output.
- `sales_analytics_portfolio.xlsx`: workbook with raw data, cleaned data, KPIs and analysis tables.
- `sales_analysis.py`: repeatable Python cleaning and analysis script.

## Python setup
1. Install Python.
2. Open terminal in this folder.
3. Run: `pip install pandas matplotlib seaborn`
4. Run: `python sales_analysis.py`

## Power BI dashboard
1. Open Power BI Desktop.
2. Get Data -> Text/CSV -> select `sales_cleaned_dataset.csv`.
3. Check data types: Order_Date = Date; Sales and Unit_Price = Decimal; Quantity = Whole number.
4. Create these measures:

```DAX
Total Sales = SUM(Sales[Sales])
Total Orders = DISTINCTCOUNT(Sales[Order_ID])
Units Sold = SUM(Sales[Quantity])
Average Order Value = DIVIDE([Total Sales], [Total Orders])
Estimated Profit = SUM(Sales[Profit_Estimate])
```

5. Add visuals:
- Cards: Total Sales, Total Orders, Units Sold, Average Order Value.
- Line chart: Month vs Total Sales.
- Bar chart: Region vs Total Sales.
- Bar/column chart: Product vs Total Sales.
- Donut chart: Category vs Total Sales.
- Slicers: Region, Category, Payment_Mode and Order_Date.

## Suggested portfolio description
Built an end-to-end sales analytics project using Python, Pandas and Power BI. Cleaned missing values, standardized inconsistent text, investigated and removed duplicate order IDs, recalculated sales metrics, and prepared KPI and trend analysis for an interactive business dashboard.

## Important assumptions
- Profit is an estimate using an assumed 18% margin, not actual company profit.
- The dataset is synthetic and created for portfolio practice, not real client data.
- Review the duplicate Order_ID before removal in a real business project; confirm business rules with the client.
