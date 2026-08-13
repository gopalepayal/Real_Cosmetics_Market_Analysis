import sqlite3
import os

DB_PATH = os.path.join(
    "..",
    "data",
    "india_market.db"
)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
    SELECT
        product_name,
        brand,
        soap_usage,
        skin_concern,
        skin_type,
        skin_tone
    FROM products
    WHERE category = 'Soap'
    AND soap_usage = 'Medical Soap'
""")

data = cursor.fetchall()

print()
print("========== MEDICAL SOAP DATA ==========")
print()

for row in data:
    print("Product:", row[0])
    print("Brand:", row[1])
    print("Soap Usage:", row[2])
    print("Skin Concern:", row[3])
    print("Skin Type:", row[4])
    print("Skin Tone:", row[5])
    print("---------------------------------------")

print()
print("Total Medical Soap:", len(data))

conn.close()