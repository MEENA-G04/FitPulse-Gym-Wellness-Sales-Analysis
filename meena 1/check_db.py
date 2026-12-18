import sqlite3
from pathlib import Path

db_file = Path(__file__).parent / "fitpulse.db"

print("Database path:", db_file.resolve())

conn = sqlite3.connect(db_file)
cursor = conn.cursor()

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'table'
""")

print("Tables:", cursor.fetchall())

cursor.execute("SELECT COUNT(*) FROM sales_enriched")

result = cursor.fetchone()

print("Total Records:", result[0])

conn.close()