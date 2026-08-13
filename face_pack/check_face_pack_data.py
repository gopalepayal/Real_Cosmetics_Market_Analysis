import sqlite3
import os

# ================= DATABASE =================

DB_PATH = os.path.join(
    "..",
    "data",
    "india_market.db"
)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ================= FETCH FACE PACK DATA =================

cursor.execute("""
SELECT
    product_id,
    product_name,
    brand,
    category,
    price,
    rating,
    reviews,
    ingredients,
    skin_type,
    skin_tone,
    skin_concern,
    product_claim,
    official_link
FROM products
WHERE category = 'Face Pack'
ORDER BY product_id
""")

rows = cursor.fetchall()

# ================= DISPLAY =================

for row in rows:
    print(row)

print()
print("Total Face Pack Products:", len(rows))

# ================= CLOSE =================

conn.close()