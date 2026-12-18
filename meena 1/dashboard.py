
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).parent
file = folder / "sales_enriched.csv"

df = pd.read_csv(file)

# Delivered orders
delivered = df[df["Status"] == "Delivered"].copy()

# 1. Product-wise delivered revenue
product_revenue = delivered.groupby("ProductName")["NetRevenue"].sum().sort_values()

# 2. Branch and PlanType delivered revenue
branch_plan = delivered.pivot_table(
    index="Branch",
    columns="PlanType",
    values="NetRevenue",
    aggfunc="sum",
    fill_value=0
)

# 3. PaymentMode-wise delivered revenue
payment_revenue = delivered.groupby("PaymentMode")["NetRevenue"].sum()

# 4. Monthly revenue: All vs Delivered
df["OrderMonth"] = pd.to_datetime(df["OrderDate"]).dt.to_period("M").astype(str)

all_monthly = df.groupby("OrderMonth")["NetRevenue"].sum()
delivered_monthly = delivered.groupby("OrderMonth")["NetRevenue"].sum()

monthly = pd.DataFrame({
    "All Orders": all_monthly,
    "Delivered": delivered_monthly
}).fillna(0)

# Create 2 x 2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# Chart 1
product_revenue.plot(kind="barh", ax=axes[0, 0])

total_revenue = product_revenue.sum()

for bar in axes[0, 0].patches:
    value = bar.get_width()
    percentage = (value / total_revenue) * 100

    axes[0, 0].text(
        value + 200,
        bar.get_y() + bar.get_height() / 2,
        f"Rs.{value:,.2f} ({percentage:.1f}%)",
        va="center",
        fontsize=8
    )
axes[0, 0].set_title("Delivered Revenue by Product")
axes[0, 0].set_xlabel("Revenue (Rs.)")
axes[0, 0].set_ylabel("Product")

# Chart 2
branch_plan.plot(kind="bar", stacked=True, ax=axes[0, 1])
axes[0, 1].set_title("Delivered Revenue by Branch and PlanType")
axes[0, 1].set_xlabel("Branch")
axes[0, 1].set_ylabel("Revenue (Rs.)")

# Chart 3
payment_revenue.plot(kind="bar", ax=axes[1, 0])
axes[1, 0].set_title("Delivered Revenue by Payment Mode")
axes[1, 0].set_xlabel("Payment Mode")
axes[1, 0].set_ylabel("Revenue (Rs.)")

# Chart 4
monthly.plot(kind="bar", ax=axes[1, 1])
axes[1, 1].set_title("Monthly Revenue: All vs Delivered")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Revenue (Rs.)")

for ax in axes.flat:
    ax.tick_params(axis="x", rotation=30)
    ax.grid(axis="y", alpha=0.2)

fig.suptitle(
    "FITPULSE SALES ANALYSIS DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0, 1, 0.95])
output = folder / "meena_sales_dashboard.png"
plt.savefig(output, dpi=300, bbox_inches="tight")
plt.show()

print("Dashboard saved:", output)