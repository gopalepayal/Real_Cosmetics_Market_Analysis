import sqlite3
import os
from collections import Counter

# =========================================================
# DATABASE PATH
# =========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(
    BASE_DIR,
    "data",
    "india_market.db"
)

# =========================================================
# CONNECT DATABASE
# =========================================================

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# =========================================================
# GET SKIN CONCERN DATA
# =========================================================

cursor.execute("""
    SELECT
        product_name,
        brand,
        category,
        skin_concern
    FROM products
    WHERE skin_concern IS NOT NULL
    AND TRIM(skin_concern) != ''
""")

rows = cursor.fetchall()

# =========================================================
# AUDIT
# =========================================================

concern_counter = Counter()
concern_products = {}

for row in rows:

    product_name = row[0]
    brand = row[1]
    category = row[2]
    skin_concern = row[3]

    concerns = str(skin_concern).split(",")

    for concern in concerns:

        concern = concern.strip()

        if not concern:
            continue

        concern_counter[concern] += 1

        if concern not in concern_products:
            concern_products[concern] = []

        concern_products[concern].append(
            (
                product_name,
                brand,
                category
            )
        )

# =========================================================
# SUMMARY
# =========================================================

print()
print("=" * 70)
print("SKIN CONCERN DATABASE AUDIT")
print("=" * 70)

print()
print("Database:", DB_PATH)
print("Total Products:", len(rows))
print("Unique Skin Concerns:", len(concern_counter))

# =========================================================
# CONCERN COUNT
# =========================================================

print()
print("=" * 70)
print("SKIN CONCERN -> PRODUCT COUNT")
print("=" * 70)

for concern in sorted(
    concern_counter.keys(),
    key=lambda x: x.lower()
):

    print(
        concern,
        "->",
        concern_counter[concern],
        "products"
    )

# =========================================================
# PRODUCTS BY CONCERN
# =========================================================

print()
print("=" * 70)
print("PRODUCTS UNDER EACH SKIN CONCERN")
print("=" * 70)

for concern in sorted(
    concern_products.keys(),
    key=lambda x: x.lower()
):

    print()
    print(
        "---",
        concern,
        "(",
        len(concern_products[concern]),
        "products ) ---"
    )

    for product in concern_products[concern]:

        print(
            "  -",
            product[0],
            "|",
            product[1],
            "|",
            product[2]
        )

# =========================================================
# CLOSE
# =========================================================

conn.close()

print()
print("=" * 70)
print("SKIN CONCERN AUDIT COMPLETED")
print("=" * 70)