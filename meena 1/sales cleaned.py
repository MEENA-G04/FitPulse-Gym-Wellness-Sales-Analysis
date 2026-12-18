import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path(__file__).parent

# Project folder
base_dir = Path(__file__).parent

# Read raw sales data
df = pd.read_csv(base_dir / "sales_raw.csv", encoding="utf-8-sig")

# Original row count
original_rows = len(df)

# Remove duplicate records
df = df.drop_duplicates()

# Standardize PaymentMode
df["PaymentMode"] = (
    df["PaymentMode"]
    .astype(str)
    .str.strip()
    .str.lower()
    .str.replace(r"\s+", "", regex=True)
    .replace({
        "upi": "UPI",
        "card": "Card",
        "netbanking": "Net Banking",
        "cash": "Cash"
    })
)

df["Status"] = df["Status"].str.strip().str.title()

df["Discount"] = pd.to_numeric(
    df["Discount"], errors="coerce"
).fillna(0.00)

df.to_csv("sales_clean.csv", index=False)
# Save cleaned data
df.to_csv(
    base_dir / "sales_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

# Cleaning log
with open(base_dir / "cleaning_log.txt", "w") as file:
    file.write(f"Original rows: {original_rows}\n")
    file.write(f"Cleaned rows: {len(df)}\n")
    file.write(f"Duplicates removed: {original_rows - len(df)}\n")

print("Data cleaning completed!")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Duplicates removed:", original_rows - len(df))
print("sales_clean.csv created successfully!")

products = pd.read_csv(base_dir / "products.csv")
members = pd.read_csv(base_dir / "members.csv")

df = pd.read_csv(base_dir / "sales_clean.csv")

df = df.merge(products, on="ProductID", how="left")
df = df.merge(members, on="MemberID", how="left")

df["OrderDate"] = pd.to_datetime(df["OrderDate"])
df["OrderMonth"] = df["OrderDate"].dt.strftime("%Y-%m")

df["GrossAmount"] = df["Quantity"] * df["UnitPrice"]
df["DiscountAmount"] = (df["GrossAmount"] * df["Discount"]).round(2)
df["NetRevenue"] = df["GrossAmount"] - df["DiscountAmount"]
df["TotalCost"] = df["Quantity"] * df["UnitCost"]
df["Profit"] = df["NetRevenue"] - df["TotalCost"]

df["OrderTier"] = np.select(
    [df["NetRevenue"] >= 3000, df["NetRevenue"] >= 1500],
    ["High", "Medium"],
    default="Low"
)

df["RevenueFlag"] = np.where(
    df["Status"].isin(["Delivered", "Pending"]),
    "Active",
    "Lost"
)

df.to_csv(base_dir / "sales_enriched.csv", index=False)
print(df.head())
df = pd.read_csv(base_dir / "sales_enriched.csv")

delivered = df[df["Status"] == "Delivered"]

orders = len(delivered)
revenue = delivered["NetRevenue"].sum()
profit = delivered["Profit"].sum()

margin = (profit / revenue * 100) if revenue else 0
aov = revenue / orders if orders else 0
median = delivered["NetRevenue"].median()

print("\n===== FITPULSE KPI SCORECARD =====")
print("Delivered Orders:", orders)
print("Net Revenue:", round(revenue, 2))
print("Total Profit:", round(profit, 2))
print("Profit Margin:", round(margin, 2), "%")
print("Average Order Value:", round(aov, 2))
print("Median Revenue:", round(median, 2))
print("Minimum Revenue:", delivered["NetRevenue"].min())
print("Maximum Revenue:", delivered["NetRevenue"].max())

lost = df[df["Status"].isin(["Cancelled", "Returned"])]
failure_rate = len(lost) / len(df) * 100

print("Cancelled/Returned Rate:", round(failure_rate, 2), "%")
print("Lost Net Revenue:", round(lost["NetRevenue"].sum(), 2))

# PRODUCT REVENUE ANALYSIS
print("\n--- PRODUCT REVENUE ---")

product_sales = delivered.groupby("ProductName")["NetRevenue"].sum()
print(product_sales)

# PRODUCT REVENUE SHARE
print("\n--- PRODUCT REVENUE SHARE ---")

product_share = (
    product_sales / product_sales.sum() * 100
).round(2)

print(product_share)

# MONTHLY REVENUE
print("\n--- MONTHLY REVENUE ---")

monthly = df.groupby("OrderMonth")["NetRevenue"].sum()
print(monthly)

# BRANCH AND PLAN TYPE
print("\n--- BRANCH x PLAN TYPE ---")

branch_plan = pd.crosstab(
    df["Branch"],
    df["PlanType"]
)

print(branch_plan)

# PAYMENT MODE ANALYSIS
print("\n--- PAYMENT MODE ---")

payment = df["PaymentMode"].value_counts()
print(payment)

print("\n--- PAYMENT MODE SHARE ---")

print((payment / len(df) * 100).round(2))

# CASH FAILURE RATE
print("\n--- CASH FAILURE RATE ---")

cash = df[df["PaymentMode"] == "Cash"]

cash_failure = (
    len(cash[cash["Status"].isin(["Cancelled", "Returned"])])
    / len(cash) * 100
) if len(cash) else 0

print(round(cash_failure, 2), "%")
df = pd.read_csv(base_dir / "sales_enriched.csv")
delivered = df[df["Status"] == "Delivered"]

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# 1. PRODUCT REVENUE
product_revenue = delivered.groupby("ProductName")["NetRevenue"].sum()

product_revenue.sort_values().plot(
    kind="barh",
    ax=axes[0, 0],
    title="Product-wise Revenue"
)

axes[0, 0].set_xlabel("Revenue (Rs.)")
axes[0, 0].set_ylabel("Product")

# 2. BRANCH VS PLAN TYPE
branch_plan = pd.crosstab(df["Branch"], df["PlanType"])

branch_plan.plot(
    kind="bar",
    stacked=True,
    ax=axes[0, 1],
    title="Branch vs Plan Type"
)

axes[0, 1].set_xlabel("Branch")
axes[0, 1].set_ylabel("Number of Orders")
axes[0, 1].tick_params(axis="x", rotation=20)

# 3. PAYMENT MODE
payment = df["PaymentMode"].value_counts()

axes[1, 0].pie(
    payment,
    labels=payment.index,
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 0].set_title("Payment Mode Distribution")

# 4. MONTHLY REVENUE COMPARISON
monthly_all = df.groupby("OrderMonth")["NetRevenue"].sum()

monthly_delivered = delivered.groupby("OrderMonth")["NetRevenue"].sum()

monthly_data = pd.DataFrame({
    "All Orders": monthly_all,
    "Delivered Orders": monthly_delivered
}).fillna(0)

monthly_data.plot(
    kind="bar",
    ax=axes[1, 1],
    title="Monthly Revenue Comparison"
)

axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Revenue (Rs.)")
axes[1, 1].tick_params(axis="x", rotation=0)

# DASHBOARD TITLE
fig.suptitle(
    "FITPULSE GYM & WELLNESS STORE - SALES DASHBOARD",
    fontsize=16,
    fontweight="bold"
)

# ADJUST DASHBOARD SPACING
plt.subplots_adjust(
    left=0.10,
    right=0.95,
    top=0.90,
    bottom=0.12,
    wspace=0.35,
    hspace=0.40
)
# SAVE DASHBOARD
output_file = base_dir / "FitPulse_Dashboard.png"

fig.savefig(
    output_file,
    dpi=150
)

print("Dashboard saved successfully:", output_file)

plt.show()