
import pandas as pd
from pathlib import Path

folder = Path(__file__).parent
df = pd.read_csv(folder / "sales_enriched.csv")

# Delivered orders only
delivered = df[df["Status"] == "Delivered"].copy()

# Summary 1: Product Revenue and Percentage Share
product_summary = delivered.groupby("ProductName")["NetRevenue"].sum().reset_index()

product_summary = product_summary.sort_values(
    by="NetRevenue", ascending=False
)

total_revenue = product_summary["NetRevenue"].sum()

product_summary["Percentage_Share"] = (
    product_summary["NetRevenue"] / total_revenue * 100
).round(2)

print("\nSUMMARY 1: PRODUCT REVENUE")
print(product_summary.to_string(index=False))


# Summary 2: Monthly Revenue Trend
df["OrderMonth"] = pd.to_datetime(df["OrderDate"]).dt.to_period("M").astype(str)

monthly_summary = df.pivot_table(
    index="OrderMonth",
    values="NetRevenue",
    aggfunc="sum"
)

monthly_summary["Delivered_Revenue"] = (
    delivered.groupby("OrderMonth")["NetRevenue"].sum()
)

monthly_summary = monthly_summary.fillna(0)

print("\nSUMMARY 2: MONTHLY REVENUE")
print(monthly_summary)


# Summary 3: Branch x PlanType Delivered Revenue Matrix
branch_plan = pd.crosstab(
    index=delivered["Branch"],
    columns=delivered["PlanType"],
    values=delivered["NetRevenue"],
    aggfunc="sum",
    margins=True,
    margins_name="Total"
).fillna(0)

print("\nSUMMARY 3: BRANCH x PLANTYPE REVENUE")
print(branch_plan)


# Summary 4: Payment Mode Mix and Percentage Share
payment_summary = df.groupby("PaymentMode").size().reset_index(name="Orders")

payment_summary["Percentage_Share"] = (
    payment_summary["Orders"] / len(df) * 100
).round(2)

print("\nSUMMARY 4: PAYMENT MODE MIX")
print(payment_summary.to_string(index=False))


# Cash Failure Rate
cash_orders = df[df["PaymentMode"] == "Cash"]

cash_failed = cash_orders[
    cash_orders["Status"].isin(["Cancelled", "Returned"])
]

cash_failure_rate = len(cash_failed) / len(cash_orders) * 100

print("\nCASH FAILURE RATE:", round(cash_failure_rate, 2), "%")

# Save summaries
product_summary.to_csv(folder / "product_summary.csv", index=False)
monthly_summary.to_csv(folder / "monthly_summary.csv")
branch_plan.to_csv(folder / "branch_plan_summary.csv")
payment_summary.to_csv(folder / "payment_summary.csv")

print("\nAll analysis summaries saved successfully!")
