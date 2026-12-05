"""
Sales Data Cleaning & Analysis Portfolio Project
Run: pip install pandas matplotlib seaborn
     python sales_analysis.py
Place sales_raw_dataset.csv in the same folder.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sales_raw_dataset.csv", parse_dates=["Order_Date"])
print("RAW DATA SHAPE:", df.shape)
print("\nMISSING VALUES:\n", df.isna().sum())
print("\nDUPLICATE ORDER IDs:", df["Order_ID"].duplicated().sum())

# Clean text columns
for col in ["City", "Region", "Product", "Category", "Payment_Mode"]:
    df[col] = df[col].astype("string").str.strip()
df["Region"] = df["Region"].str.title()
df["Product"] = df["Product"].str.title()

# Handle missing values
df["City"] = df["City"].fillna("Unknown")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median()).round().astype(int)
df["Discount"] = pd.to_numeric(df["Discount"], errors="coerce").fillna(0)
df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")

# Remove duplicate order IDs and recalculate sales
df = df.drop_duplicates(subset=["Order_ID"], keep="first").copy()
df["Sales"] = (df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"])).round(2)
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
df["Profit_Estimate"] = (df["Sales"] * 0.18).round(2)

df.to_csv("sales_cleaned_dataset.csv", index=False)

print("\nCLEANED DATA SHAPE:", df.shape)
print("TOTAL SALES:", round(df["Sales"].sum(), 2))
print("TOTAL ORDERS:", df["Order_ID"].nunique())
print("TOTAL UNITS:", int(df["Quantity"].sum()))
print("AVERAGE ORDER VALUE:", round(df["Sales"].mean(), 2))
print("\nSALES BY REGION:\n", df.groupby("Region")["Sales"].sum().sort_values(ascending=False))
print("\nSALES BY PRODUCT:\n", df.groupby("Product")["Sales"].sum().sort_values(ascending=False))

monthly = df.groupby("Month", as_index=False)["Sales"].sum()
plt.figure(figsize=(10, 5))
sns.lineplot(data=monthly, x="Month", y="Sales", marker="o")
plt.xticks(rotation=45)
plt.title("Monthly Sales Trend")
plt.tight_layout()
plt.savefig("monthly_sales_trend.png", dpi=150)
plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(data=df.groupby("Region", as_index=False)["Sales"].sum(),
            x="Region", y="Sales")
plt.title("Sales by Region")
plt.tight_layout()
plt.savefig("sales_by_region.png", dpi=150)
plt.show()
