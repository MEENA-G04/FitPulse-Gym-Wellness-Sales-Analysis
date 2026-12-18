# End-to-End Data Analysis Assessment — FitPulse Gym & Wellness Store

**Student:** Meena  
**Domain:** Fitness & Supplement Retail Analytics  
**Tools:** Python (`csv`, `numpy`, `pandas`, `matplotlib`) + SQL  

---

## Business Scenario
You have been hired as a Junior Data Analyst at **FitPulse Gym & Wellness Store**. The retail head has exported raw March–April 2026 merchandise & supplement sales (`sales_raw.csv`) alongside separate catalog (`products.csv`) and gym member (`members.csv`) tables.  
Management wants to know which branches and membership plans drive the most supplement/gear revenue, how much revenue is lost to cancellations/returns, and what actions to take next month.

---

## Files Provided in Your Folder
| File | Description |
| :--- | :--- |
| [sales_raw.csv](sales_raw.csv) | 23 raw sales rows (contains duplicates, blank discounts, extra spaces & mixed text case) |
| [products.csv](products.csv) | 5 fitness products (`ProductID`, `ProductName`, `Category`, `UnitPrice`, `UnitCost`) |
| [members.csv](members.csv) | 6 gym members (`MemberID`, `MemberName`, `Branch`, `PlanType`) |

---

## Setup: Install Required Python Packages (Run Once)
Before starting Stage 3 & Stage 4, open your terminal/PowerShell and install `numpy`, `pandas`, and `matplotlib`:
```powershell
pip install numpy pandas matplotlib
```
*(If `pip` is not recognized, use `python -m pip install numpy pandas matplotlib`.)*

Verify the installation:
```powershell
python -c "import numpy, pandas, matplotlib; print('All packages ready!')"
```

---

## End-to-End Tasks & Deliverables

### Stage 1: Data Cleaning (Keep `sales_raw.csv` Untouched!)
Write a Python script (e.g., `clean_data.py`) to:
1. Remove exact duplicate rows (`23` rows -> `20` unique sales).
2. Clean `PaymentMode` (strip spaces, collapse double spaces, standardize to **4 values**: `UPI`, `Card`, `Net Banking`, `Cash`).
3. Standardize `Status` to Title Case (`Delivered`, `Pending`, `Cancelled`, `Returned`).
4. Replace blank `Discount` cells with `0.00` (and document this assumption).
5. Save the clean output as **`sales_clean.csv`** and print a **Cleaning Log** (problem found, rows affected, action taken).

### Stage 2: Data Enrichment & Business Metrics
Join `sales_clean.csv` with `products.csv` (on `ProductID`) and `members.csv` (on `MemberID`) using Python (and verify with SQL `JOIN`s):
1. Extract `OrderMonth` (`YYYY-MM`, e.g., `2026-03`, `2026-04`).
2. Calculate:
   - `GrossAmount = Quantity * UnitPrice`
   - `DiscountAmount = ROUND(GrossAmount * Discount, 2)`
   - `NetRevenue = ROUND(GrossAmount - DiscountAmount, 2)`
   - `TotalCost = ROUND(Quantity * UnitCost, 2)`
   - `Profit = ROUND(NetRevenue - TotalCost, 2)`
3. Add conditional columns:
   - `OrderTier`: `"High"` (`>= 3000`), `"Medium"` (`>= 1500`), else `"Low"`
   - `RevenueFlag`: `"Active"` if `Status` in `("Delivered", "Pending")`, else `"Lost"`
4. Save the enriched dataset as **`sales_enriched.csv`**.

### Stage 3: Analysis with NumPy, Pandas & SQL
1. Compute an **Executive KPI Scorecard** using **NumPy** (`np.sum`, `np.mean`, `np.median`, `np.min`, `np.max`) for **Delivered orders only** (`Status == "Delivered"`):
   - Delivered Orders, Delivered Net Revenue, Delivered Profit, Profit Margin %, AOV & Median, and Cancelled/Returned Rate (% & Rs. lost).
2. Build **4 Summaries** in Pandas (and cross-check with SQL `GROUP BY` / `CASE` queries):
   - **Summary 1:** Delivered Revenue & `% Share` by `ProductName` (`groupby` sorted descending).
   - **Summary 2:** Monthly Revenue Trend (`2026-03` vs. `2026-04` — remember to check date range context!).
   - **Summary 3:** **2D Matrix** of `Branch × PlanType` Delivered Revenue using `pd.crosstab(..., margins=True)`.
   - **Summary 4:** Payment Mode Mix & `% Share` (plus check Cash failure rate!).

### Stage 4: Matplotlib Visualization & Insights
1. Build and save a **2×2 Executive Summary Dashboard** (`meena_sales_dashboard.png`) using `matplotlib.pyplot` (`plt.subplots(2, 2)`):
   - **Top-Left:** Horizontal Bar Chart (`barh`) — Delivered Revenue by Product (sorted, with `Rs.` and `%` labels).
   - **Top-Right:** Stacked Bar Chart — Delivered Revenue by `Branch` & `PlanType`.
   - **Bottom-Left:** Bar Chart — Delivered Revenue by `PaymentMode`.
   - **Bottom-Right:** Grouped Bar Chart — Monthly Revenue Trend (All vs. Delivered).
2. Write **3 Business Insights** using the formula **Observation + Specific Number + Business Action** (covering Supplements vs. Gear mix, Branch × PlanType white space, and Payment/COD risk).

---

## Submission Checklist
- `sales_clean.csv` + Cleaning Log
- `sales_enriched.csv`
- Python script(s) (`.py`) + SQL verification file (`.sql`)
- `meena_sales_dashboard.png` (2×2 Matplotlib figure)
- 3 Insight Statements (Observation + Number + Action)
