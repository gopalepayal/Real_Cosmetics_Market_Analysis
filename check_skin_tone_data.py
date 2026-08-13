import sqlite3

db_path = "data/india_market.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

query = """
SELECT category, product_name, brand, skin_tone
FROM products
WHERE skin_tone IS NOT NULL
AND TRIM(skin_tone) != ''
ORDER BY category, product_name
"""

cursor.execute(query)
rows = cursor.fetchall()

print("\n===== SKIN TONE DATA AUDIT =====\n")

for i, row in enumerate(rows, 1):
    print(f"{i}. Category: {row[0]}")
    print(f"   Product: {row[1]}")
    print(f"   Brand: {row[2]}")
    print(f"   Skin Tone: {row[3]}")
    print("-" * 80)

conn.close()