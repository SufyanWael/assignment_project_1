from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
df = pd.read_csv("dirty_cafe_sales.csv")
chart_folder = Path("charts")
chart_folder.mkdir(exist_ok=True)
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()
df = df.replace(["ERROR", "UNKNOWN"], pd.NA)
number_columns = ["Quantity", "Price Per Unit", "Total Spent"]
for column in number_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")
df["Transaction Date"] = pd.to_datetime(
    df["Transaction Date"], errors="coerce"
)
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates().copy()
print("Missing values before filling:")
print(df.isna().sum())
price_guess = df["Total Spent"] / df["Quantity"]
known_prices = [1, 1.5, 2, 3, 4, 5]
price_mask = (
    df["Price Per Unit"].isna()
    & price_guess.isin(known_prices)
)
df.loc[price_mask, "Price Per Unit"] = price_guess[price_mask]
item_prices = (
    df.dropna(subset=["Item", "Price Per Unit"])
    .groupby("Item")["Price Per Unit"]
    .first()
)
price_mask = (
    df["Price Per Unit"].isna()
    & df["Item"].map(item_prices).notna()
)
df.loc[price_mask, "Price Per Unit"] = (
    df.loc[price_mask, "Item"].map(item_prices)
)
quantity_guess = df["Total Spent"] / df["Price Per Unit"]
quantity_mask = (
    df["Quantity"].isna()
    & quantity_guess.between(1, 5)
    & (quantity_guess == quantity_guess.round())
)
df.loc[quantity_mask, "Quantity"] = quantity_guess[quantity_mask]
total_mask = (
    df["Total Spent"].isna()
    & df["Quantity"].notna()
    & df["Price Per Unit"].notna()
)
df.loc[total_mask, "Total Spent"] = (
    df.loc[total_mask, "Quantity"]
    * df.loc[total_mask, "Price Per Unit"]
)
chart_data = df.copy()
for column in ["Item", "Payment Method", "Location"]:
    df[column] = df[column].fillna(df[column].mode()[0])
for column in number_columns:
    df[column] = df[column].fillna(df[column].median())
df["Quantity"] = df["Quantity"].round().astype(int)
df["Transaction Date"] = df["Transaction Date"].fillna(
    df["Transaction Date"].median()
)
df.to_csv("cleaned_cafe_sales.csv", index=False)
print("Missing values after filling:", df.isna().sum().sum())
print("Cleaned file saved as cleaned_cafe_sales.csv")
sns.set_theme(style="whitegrid")
known_dates = chart_data.dropna(
    subset=["Transaction Date", "Total Spent"]
)
monthly_sales = known_dates.groupby(
    known_dates["Transaction Date"].dt.strftime("%Y-%m")
)["Total Spent"].sum()
plt.figure(figsize=(9, 5))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker="o")
plt.title("Cafe Sales by Month (Known Dates)")
plt.xlabel("Month")
plt.ylabel("Total Spent")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(chart_folder / "monthly_sales.png")
product_sales = (
    chart_data.dropna(subset=["Item", "Total Spent"])
    .groupby("Item")["Total Spent"]
    .sum()
    .sort_values()
)
plt.figure(figsize=(8, 5))
sns.barplot(
    x=product_sales.values,
    y=product_sales.index,
    color="steelblue"
)
plt.title("Total Spent by Known Product")
plt.xlabel("Total Spent")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(chart_folder / "sales_by_product.png")
payment_counts = chart_data["Payment Method"].dropna().value_counts()
plt.figure(figsize=(8, 5))
sns.barplot(
    x=payment_counts.index,
    y=payment_counts.values,
    color="teal"
)
plt.title("Transactions by Known Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(chart_folder / "payment_methods.png")
spending = chart_data["Total Spent"].dropna()
plt.figure(figsize=(8, 5))
sns.histplot(spending, bins=15, color="orange")
plt.title("Transaction Spending Distribution")
plt.xlabel("Total Spent")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.savefig(chart_folder / "spending_distribution.png")
print("Charts saved in the charts folder")
plt.show()
