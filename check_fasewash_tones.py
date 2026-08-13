import sqlite3

DB_PATH = "data/india_market.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

rows = cursor.execute("""
    SELECT
        product_id,
        product_name,
        brand,
        skin_concern,
        skin_tone
    FROM products
    WHERE category = 'Face Wash'
    ORDER BY product_id
""").fetchall()

print("\n" + "=" * 100)
print("FACE WASH - CURRENT SKIN TONE DATA")
print("=" * 100)

for product_id, product_name, brand, concern, tone in rows:
    print(f"\nID       : {product_id}")
    print(f"Product  : {product_name}")
    print(f"Brand    : {brand}")
    print(f"Concern  : {concern}")
    print(f"Tone     : {tone}")
    print("-" * 100)

conn.close()

print("\nTotal Face Wash products:", len(rows))