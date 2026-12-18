import pandas as pd
import sqlite3
from pathlib import Path

folder = Path(__file__).parent

csv_file = folder / "sales_enriched.csv"
db_file = folder / "fitpulse.db"

df = pd.read_csv(csv_file)

conn = sqlite3.connect(db_file)

df.to_sql("sales_enriched", conn, if_exists="replace", index=False)

conn.close()

print("CSV imported successfully!")
print("Total records:", len(df))