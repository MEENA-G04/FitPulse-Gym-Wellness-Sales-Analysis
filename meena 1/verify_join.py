import sqlite3
import pandas as pd
from pathlib import Path

folder = Path(__file__).parent
db_path = folder / "fitpulse.db"

conn = sqlite3.connect(db_path)

# Import the three source tables
files = {
    "sales_clean": "sales_clean.csv",
    "products": "products.csv",
    "members": "members.csv"
}

for table, filename in files.items():
    df = pd.read_csv(folder / filename)
    df.to_sql(table, conn, if_exists="replace", index=False)

# Verify both JOIN operations
query = """
SELECT
    s.OrderID,
    p.ProductName,
    p.Category,
    m.Branch,
    m.PlanType
FROM sales_clean s
INNER JOIN products p
    ON s.ProductID = p.ProductID
INNER JOIN members m
    ON s.MemberID = m.MemberID;
"""

result = pd.read_sql_query(query, conn)

print("SQL JOIN VERIFICATION")
print(result.to_string(index=False))
print("\nTotal Joined Records:", len(result))

conn.close()