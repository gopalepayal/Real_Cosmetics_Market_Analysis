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


# ================= REMOVE DUPLICATES =================

cursor.execute("""
DELETE FROM products
WHERE category = 'Face Pack'
AND product_id NOT IN (
    SELECT MIN(product_id)
    FROM products
    WHERE category = 'Face Pack'
    GROUP BY product_name, brand
)
""")


# ================= SKIN TONE =================

all_tones = (
    "Very Fair,Fair,Wheatish,"
    "Light Brown,Medium Brown,Deep Brown"
)


# ================= FACE PACK SKIN DATA =================

updates = [

    (
        all_tones,
        "Tan, Dullness, Uneven Skin Tone",
        "Ubtan Detan Face Pack",
        "Mamaearth"
    ),

    (
        all_tones,
        "Tan, Dullness, Oiliness",
        "Coffee Clay Face Mask",
        "MCaffeine"
    ),

    (
        all_tones,
        "Tan, Dullness, Uneven Skin Tone",
        "D-Tan Face Pack",
        "O3+"
    ),

    (
        all_tones,
        "Acne, Oiliness, Blackheads",
        "Neem Face Pack",
        "Himalaya"
    ),

    (
        all_tones,
        "Oiliness, Open Pores, Dullness",
        "Clay It Cool Clay Mask",
        "Nykaa"
    ),

    (
        all_tones,
        "Oiliness, Dullness, Uneven Skin Tone",
        "Green Tea Face Mask",
        "Plum"
    ),

    (
        all_tones,
        "Dullness, Pigmentation, Uneven Skin Tone",
        "Vitamin C Face Mask",
        "Dot & Key"
    )
]


# ================= UPDATE DATA =================

for skin_tone, skin_concern, product_name, brand in updates:

    cursor.execute(
        """
        UPDATE products
        SET skin_tone = ?,
            skin_concern = ?
        WHERE product_name = ?
        AND brand = ?
        AND category = 'Face Pack'
        """,
        (
            skin_tone,
            skin_concern,
            product_name,
            brand
        )
    )


# ================= SAVE =================

conn.commit()


# ================= CHECK TOTAL =================

cursor.execute("""
SELECT COUNT(*)
FROM products
WHERE category = 'Face Pack'
""")

count = cursor.fetchone()[0]


conn.close()


print("Face Pack data updated successfully")
print("Total Face Pack Products:", count)
print("Skin Tone and Skin Concern added successfully")