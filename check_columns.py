import sqlite3

DB_PATH = "data/india_market.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(products)")

columns = cursor.fetchall()

print("\n===== PRODUCTS TABLE COLUMNS =====\n")

for column in columns:
    print(
        f"Name: {column[1]} | "
        f"Type: {column[2]}"
    )

conn.close()