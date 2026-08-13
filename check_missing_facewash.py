import sqlite3

db_path = "data/india_market.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

query = """
SELECT product_name, skin_concern
FROM products
WHERE category = 'Face Wash'
AND skin_concern IS NOT NULL
AND TRIM(skin_concern) != ''
LIMIT 10
"""

cursor.execute(query)
rows = cursor.fetchall()

print("\n===== EXISTING FACE WASH SKIN CONCERNS =====\n")

for i, row in enumerate(rows, 1):
    print(f"{i}. Product: {row[0]}")
    print(f"   Skin Concern: {row[1]}")
    print("-" * 80)

conn.close()