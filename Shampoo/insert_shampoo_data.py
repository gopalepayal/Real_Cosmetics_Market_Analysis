import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "india_market.db"
)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# =========================================================
# SHAMPOO DATA
# =========================================================

products = [

    (
        "L'Oréal Paris Hyaluron Moisture Shampoo",
        "L'Oréal Paris",
        499,
        4.4,
        5400,
        "Hyaluronic Acid",
        "Dry, Frizzy",
        "Women",
        "Dryness, Frizz, Dehydration",
        "Hydrates dry hair and helps control frizz",
        "https://www.lorealparis.co.in/"
    ),

    (
        "L'Oréal Paris Hyaluron Pure Shampoo",
        "L'Oréal Paris",
        499,
        4.4,
        3200,
        "Salicylic Acid, Hyaluronic Acid",
        "Oily, Normal",
        "Unisex",
        "Oiliness, Scalp Build-up",
        "Helps cleanse oily scalp and hydrate lengths",
        "https://www.lorealparis.co.in/"
    ),

    (
        "L'Oréal Paris Glycolic Gloss Shampoo",
        "L'Oréal Paris",
        399,
        4.4,
        3000,
        "Glycolic Acid",
        "Dull, Normal",
        "Women",
        "Dullness, Roughness",
        "Helps improve shine and smoothness",
        "https://www.lorealparis.co.in/"
    ),

    (
        "L'Oréal Professionnel Absolut Repair Shampoo",
        "L'Oréal Professionnel",
        850,
        4.5,
        18000,
        "Repair Actives, Protein",
        "Damaged, Dry",
        "Unisex",
        "Damage, Dryness, Breakage",
        "Helps repair and strengthen damaged hair",
        "https://www.lorealprofessionnel.in/"
    ),

    (
        "L'Oréal Professionnel Xtenso Care Shampoo",
        "L'Oréal Professionnel",
        850,
        4.5,
        9000,
        "Pro-Keratin, Smoothing Actives",
        "Frizzy, Chemically Treated",
        "Unisex",
        "Frizz, Roughness, Damage",
        "Helps smooth and manage treated hair",
        "https://www.lorealprofessionnel.in/"
    ),

    (
        "L'Oréal Professionnel Vitamino Color Shampoo",
        "L'Oréal Professionnel",
        900,
        4.5,
        7500,
        "Resveratrol, Protective Actives",
        "Color Treated",
        "Women",
        "Color Damage, Dryness",
        "Helps protect color-treated hair",
        "https://www.lorealprofessionnel.in/"
    ),

    (
        "TRESemmé Keratin Smooth Shampoo",
        "TRESemme",
        335,
        4.4,
        15000,
        "Keratin, Argan Oil",
        "Dry, Frizzy",
        "Women",
        "Frizz, Roughness, Dryness",
        "Smooths frizzy hair and improves manageability",
        "https://www.tresemme.in/"
    ),

    (
        "TRESemmé Hair Fall Defense Shampoo",
        "TRESemme",
        350,
        4.3,
        8500,
        "Keratin, Hair Strengthening Actives",
        "Weak, Normal",
        "Unisex",
        "Hair Fall, Breakage",
        "Helps strengthen weak and fragile hair",
        "https://www.tresemme.in/"
    ),

    (
        "TRESemmé Smooth & Shine Shampoo",
        "TRESemme",
        330,
        4.4,
        7000,
        "Argan Oil, Vitamin E",
        "Dry, Frizzy",
        "Women",
        "Frizz, Dryness, Dullness",
        "Improves smoothness and shine",
        "https://www.tresemme.in/"
    ),

    (
        "Dove Intense Repair Shampoo",
        "Dove",
        310,
        4.4,
        25000,
        "Keratin Actives, Repair Actives",
        "Damaged, Dry",
        "Women",
        "Damage, Breakage, Dryness",
        "Helps repair damaged hair",
        "https://www.dove.com/in/"
    ),

    (
        "Dove Hair Fall Rescue Shampoo",
        "Dove",
        320,
        4.3,
        18000,
        "Nutri-Lock Actives, Protein",
        "Weak, Dry",
        "Women",
        "Hair Fall, Breakage",
        "Helps strengthen hair and reduce breakage",
        "https://www.dove.com/in/"
    ),

    (
        "Dove Dry Scalp Care Shampoo",
        "Dove",
        330,
        4.3,
        5000,
        "Moisturising Actives",
        "Dry Scalp, Dry",
        "Unisex",
        "Dryness, Scalp Irritation",
        "Helps moisturise dry scalp and hair",
        "https://www.dove.com/in/"
    ),

    (
        "Head & Shoulders Anti-Dandruff Shampoo",
        "Head & Shoulders",
        299,
        4.4,
        30000,
        "Anti-Dandruff Actives",
        "Oily, Normal",
        "Unisex",
        "Dandruff, Scalp Build-up",
        "Helps control dandruff and scalp build-up",
        "https://headandshoulders.co.in/"
    ),

    (
        "Head & Shoulders Cool Menthol Shampoo",
        "Head & Shoulders",
        330,
        4.4,
        12000,
        "Menthol, Anti-Dandruff Actives",
        "Oily, Normal",
        "Men",
        "Dandruff, Oily Scalp",
        "Cleanses scalp and helps control dandruff",
        "https://headandshoulders.co.in/"
    ),

    (
        "Pantene Hair Science Deep Repair Shampoo",
        "Pantene",
        399,
        4.3,
        5000,
        "Pro-V Nutrients, Protein",
        "Damaged, Dry",
        "Women",
        "Damage, Dryness, Breakage",
        "Helps strengthen and repair damaged hair",
        "https://www.pantene.in/"
    ),

    (
        "Pantene Lively Clean Shampoo",
        "Pantene",
        299,
        4.3,
        4000,
        "Pro-V Nutrients, Cleansing Actives",
        "Oily, Normal",
        "Unisex",
        "Oiliness, Scalp Build-up",
        "Deep cleanses hair and scalp",
        "https://www.pantene.in/"
    ),

    (
        "Sunsilk Luscious Thick & Long Shampoo",
        "Sunsilk",
        245,
        4.3,
        12000,
        "Biotin, Protein",
        "Normal, Thin",
        "Women",
        "Hair Thinning, Weak Hair",
        "Helps hair look thicker and stronger",
        "https://www.sunsilk.in/"
    ),

    (
        "Sunsilk Oil Blends Frizz Smooth Shampoo",
        "Sunsilk",
        245,
        4.3,
        8000,
        "Argan Oil, Coconut Oil",
        "Dry, Frizzy",
        "Women",
        "Frizz, Dryness, Roughness",
        "Helps smooth dry and frizzy hair",
        "https://www.sunsilk.in/"
    ),

    (
        "Clinic Plus Strong & Long Shampoo",
        "Clinic Plus",
        220,
        4.3,
        20000,
        "Milk Protein, Almond Oil",
        "Normal, Dry",
        "Women",
        "Weak Hair, Breakage",
        "Helps strengthen hair",
        "https://www.clinicplus.in/"
    ),

    (
        "Clinic Plus Strength & Shine Shampoo",
        "Clinic Plus",
        220,
        4.2,
        7000,
        "Milk Protein, Conditioning Actives",
        "Normal",
        "Women",
        "Weak Hair, Dullness",
        "Helps improve strength and shine",
        "https://www.clinicplus.in/"
    ),

    (
        "Matrix Mega Smooth Shampoo",
        "Matrix",
        525,
        4.5,
        6000,
        "Almond Oil, Conditioning Actives",
        "Dry, Frizzy",
        "Women",
        "Frizz, Dryness, Roughness",
        "Helps smooth and control frizz",
        "https://www.matrix.in/"
    ),

    (
        "Matrix InstaCure Shampoo",
        "Matrix",
        650,
        4.5,
        4500,
        "Protein, Repair Actives",
        "Damaged, Chemically Treated",
        "Unisex",
        "Damage, Breakage, Roughness",
        "Helps repair and strengthen damaged hair",
        "https://www.matrix.in/"
    ),

    (
        "WishCare Multi-Peptide Anti Hairfall Shampoo",
        "WishCare",
        499,
        4.4,
        5000,
        "Peptides, Redensyl, Anagain",
        "Thinning, Normal",
        "Unisex",
        "Hair Fall, Hair Thinning",
        "Supports stronger-looking and fuller hair",
        "https://www.mywishcare.com/"
    ),

    (
        "WishCare AHA BHA Anti-Dandruff Shampoo",
        "WishCare",
        499,
        4.4,
        3500,
        "AHA, BHA, Salicylic Acid",
        "Oily, Normal",
        "Unisex",
        "Dandruff, Scalp Build-up, Oiliness",
        "Helps exfoliate scalp and control dandruff",
        "https://www.mywishcare.com/"
    ),

    (
        "WishCare Triple Bond Repair Shampoo",
        "WishCare",
        499,
        4.3,
        2200,
        "Bond Repair Actives, Amino Acids",
        "Damaged, Dry",
        "Unisex",
        "Damage, Breakage, Roughness",
        "Helps strengthen and repair damaged hair",
        "https://www.mywishcare.com/"
    ),

    (
        "Bare Anatomy Anti Hair Fall Shampoo",
        "Bare Anatomy",
        599,
        4.4,
        2500,
        "Caffeine, Biotin, Hair Growth Actives",
        "Thinning, Normal",
        "Unisex",
        "Hair Fall, Hair Thinning",
        "Supports stronger and healthier-looking hair",
        "https://www.bareanatomy.com/"
    ),

    (
        "Mamaearth Onion Shampoo",
        "Mamaearth",
        399,
        4.3,
        10000,
        "Onion Extract, Plant Keratin",
        "Dry, Normal",
        "Unisex",
        "Hair Fall, Breakage, Dryness",
        "Helps reduce breakage and support stronger hair",
        "https://mamaearth.in/"
    ),

    (
        "Himalaya Anti-Dandruff Shampoo",
        "Himalaya",
        220,
        4.3,
        15000,
        "Tea Tree Oil, Aloe Vera",
        "Oily, Normal",
        "Unisex",
        "Dandruff, Scalp Build-up",
        "Helps control dandruff and cleanse scalp",
        "https://himalayawellness.in/"
    ),

    (
        "Love Beauty & Planet Argan Oil & Lavender Shampoo",
        "Love Beauty & Planet",
        450,
        4.3,
        2500,
        "Argan Oil, Lavender Oil",
        "Dry, Frizzy",
        "Women",
        "Frizz, Dryness, Roughness",
        "Helps smooth and nourish dry hair",
        "https://lovebeautyandplanet.in/"
    ),

    (
        "Plum Coconut Milk & Peptides Shampoo",
        "Plum",
        575,
        4.4,
        1800,
        "Coconut Milk, Peptides",
        "Dry, Damaged",
        "Women",
        "Dryness, Damage, Roughness",
        "Helps nourish and strengthen dry hair",
        "https://plumgoodness.com/"
    )
]

# =========================================================
# INSERT
# =========================================================

query = """
INSERT INTO products
(
    product_name,
    brand,
    category,
    price,
    rating,
    reviews,
    ingredients,
    hair_type,
    gender,
    hair_concern,
    product_claim,
    official_link
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

inserted = 0

for product in products:

    product_name = product[0]

    # Avoid duplicate products
    exists = cursor.execute(
        """
        SELECT COUNT(*)
        FROM products
        WHERE category = ?
        AND product_name = ?
        """,
        ("Shampoo", product_name)
    ).fetchone()[0]

    if exists:
        continue

    cursor.execute(
        query,
        (
            product[0],
            product[1],
            "Shampoo",
            product[2],
            product[3],
            product[4],
            product[5],
            product[6],
            product[7],
            product[8],
            product[9],
            product[10]
        )
    )

    inserted += 1


conn.commit()

# =========================================================
# RESULT
# =========================================================

count = cursor.execute(
    "SELECT COUNT(*) FROM products WHERE category = ?",
    ("Shampoo",)
).fetchone()[0]

print("========================================")
print("SHAMPOO DATA INSERT COMPLETED")
print("========================================")
print("New products inserted:", inserted)
print("Total Shampoo products:", count)

print("\nGender:")
for row in cursor.execute(
    """
    SELECT gender, COUNT(*)
    FROM products
    WHERE category = ?
    GROUP BY gender
    """,
    ("Shampoo",)
).fetchall():
    print(row[0], "|", row[1])

print("\nBrands:", cursor.execute(
    """
    SELECT COUNT(DISTINCT brand)
    FROM products
    WHERE category = ?
    """,
    ("Shampoo",)
).fetchone()[0])

print("========================================")

conn.close()