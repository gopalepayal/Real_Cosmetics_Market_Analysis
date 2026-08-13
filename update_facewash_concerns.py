import sqlite3

db_path = "data/india_market.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

updates = [
    ("Refreshing Facial Wash", "Simple", "Dehydration, Roughness"),
    ("Purifying Neem Face Wash", "Himalaya", "Oiliness"),
    ("Oily Skin Cleanser", "Cetaphil", "Oiliness"),
]

for product_name, brand, concern in updates:
    cursor.execute("""
        UPDATE products
        SET skin_concern = ?
        WHERE product_name = ?
        AND brand = ?
        AND category = 'Face Wash'
    """, (concern, product_name, brand))

conn.commit()

print("\n===== FACE WASH CONCERNS UPDATED =====\n")

cursor.execute("""
    SELECT product_name, brand, skin_concern
    FROM products
    WHERE category = 'Face Wash'
    AND product_name IN (
        'Refreshing Facial Wash',
        'Purifying Neem Face Wash',
        'Oily Skin Cleanser'
    )
""")

for row in cursor.fetchall():
    print(f"Product: {row[0]}")
    print(f"Brand: {row[1]}")
    print(f"Skin Concern: {row[2]}")
    print("-" * 60)

conn.close()

print("\nDone! Face Wash missing concerns updated successfully.")