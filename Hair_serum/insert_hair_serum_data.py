import sqlite3
import os

# =========================================================
# DATABASE
# =========================================================

DB_NAME = os.path.join(
    "data",
    "india_market.db"
)

# =========================================================
# HAIR SERUM DATA
# =========================================================

hair_serum_data = [

    (
        "Streax Professional Vitariche Gloss Hair Serum",
        "Streax Professional",
        340,
        4.4,
        134039,
        "All Hair Types",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Vitamin E, Walnut Oil",
        "Frizz control, smoothness and shine"
    ),

    (
        "Livon Hair Serum",
        "Livon",
        390,
        4.4,
        145816,
        "All Hair Types",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Argan Oil, Vitamin E",
        "Smooth, frizz-free and glossy hair"
    ),

    (
        "Streax Hair Serum Vitalized with Walnut Oil",
        "Streax",
        495,
        4.4,
        57994,
        "All Hair Types",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Walnut Oil, Vitamin E",
        "Smooth and shiny hair"
    ),

    (
        "L'Oréal Paris Hyaluron Moisture Hair Serum",
        "L'Oréal Paris",
        419,
        4.4,
        5400,
        "Dry, Frizzy",
        "Unisex",
        "Dryness, Frizz, Dehydration",
        "Hyaluronic Acid",
        "Moisturised and frizz-free hair"
    ),

    (
        "L'Oréal Paris Glycolic Gloss Hair Serum",
        "L'Oréal Paris",
        399,
        4.4,
        3000,
        "Dull, Porous",
        "Unisex",
        "Dullness, Roughness, Frizz",
        "Glycolic Acid",
        "Glossy and smooth-looking hair"
    ),

    (
        "L'Oréal Professionnel Liss Unlimited Leave-In Serum",
        "L'Oréal Professionnel",
        1200,
        4.5,
        12684,
        "Frizzy, Unruly",
        "Unisex",
        "Frizz, Roughness",
        "Keratin, Smoothing Agents",
        "Frizz control and smoothness"
    ),

    (
        "L'Oréal Professionnel Xtenso Care Serum",
        "L'Oréal Professionnel",
        795,
        4.5,
        22200,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness, Damage",
        "Pro-Keratin, Smoothing Agents",
        "Smooth and frizz-free hair"
    ),

    (
        "L'Oréal Professionnel Serioxyl Advanced Density Activator",
        "L'Oréal Professionnel",
        995,
        4.4,
        4934,
        "Thinning Hair",
        "Unisex",
        "Hair Thinning, Hair Density",
        "Stemoxydine",
        "Helps improve appearance of hair density"
    ),

    (
        "Minimalist 18% Hair Growth Actives Hair Serum",
        "Minimalist",
        799,
        4.3,
        5000,
        "All Hair Types",
        "Unisex",
        "Hair Fall, Hair Thinning",
        "Capixyl, Redensyl, Anagain",
        "Supports hair growth and reduces hair fall"
    ),

    (
        "Minimalist Frizz Control Complex SPF 30 Hair Serum",
        "Minimalist",
        599,
        4.3,
        3000,
        "All Hair Types",
        "Unisex",
        "Frizz, Dryness, Sun Damage",
        "Frizz Control Complex, UV Filters",
        "Frizz control and UV protection"
    ),

    (
        "Minimalist Maleic Bond Repair Complex 5% Hair Serum",
        "Minimalist",
        499,
        4.4,
        12546,
        "Damaged, Chemically Treated",
        "Unisex",
        "Hair Damage, Breakage, Roughness",
        "Maleic Acid",
        "Hair repair and strengthening"
    ),

    (
        "Minimalist CPH Complex & Oligopeptide 0.8% Anti-Dandruff Hair Serum",
        "Minimalist",
        499,
        4.4,
        1500,
        "All Hair Types",
        "Unisex",
        "Dandruff, Scalp Build-up",
        "CPH Complex, Oligopeptide",
        "Anti-dandruff and scalp care"
    ),

    (
        "Minimalist Hair Repair Complex 5% Hair Serum",
        "Minimalist",
        499,
        4.3,
        2500,
        "Damaged, Dry",
        "Unisex",
        "Damage, Breakage, Dryness",
        "Maleic Acid, Repair Actives",
        "Helps repair damaged hair"
    ),

    (
        "Bare Anatomy Ultra Smoothing Hair Serum",
        "Bare Anatomy",
        475,
        4.4,
        5997,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Smoothing Actives",
        "Smooth and frizz-controlled hair"
    ),

    (
        "Bare Anatomy EXPERT Damage Repair Hair Serum",
        "Bare Anatomy",
        475,
        4.6,
        1200,
        "Damaged, Dry",
        "Unisex",
        "Damage, Breakage, Dryness",
        "Repair Actives, Proteins",
        "Damage repair and strengthening"
    ),

    (
        "Bare Anatomy Advanced Hair Growth Serum",
        "Bare Anatomy",
        729,
        4.7,
        2100,
        "All Hair Types",
        "Unisex",
        "Hair Fall, Hair Thinning",
        "Hair Growth Actives",
        "Supports hair growth and density"
    ),

    (
        "Plum Coconut & Squalane Nutri-Shine Hair Serum",
        "Plum",
        499,
        4.4,
        3000,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Coconut Oil, Squalane",
        "Controls frizz and adds shine"
    ),

    (
        "TRESemme Keratin Smooth Anti-Frizz Hair Serum",
        "TRESemme",
        399,
        4.4,
        3000,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Keratin, Argan Oil",
        "Smoother and frizz-controlled hair"
    ),

    (
        "Wella Professionals Oil Reflections Luminous Smoothing Oil",
        "Wella Professionals",
        750,
        4.5,
        9895,
        "All Hair Types",
        "Unisex",
        "Frizz, Dryness, Dullness",
        "Camellia Oil, Macadamia Oil",
        "Smoothness and luminous shine"
    ),

    (
        "Pilgrim Korean Rice Water & Collagen Damage Repair Hair Serum",
        "Pilgrim",
        599,
        4.3,
        2500,
        "Dry, Damaged",
        "Unisex",
        "Damage, Dryness, Breakage",
        "Rice Water, Collagen",
        "Damage repair and smoother hair"
    ),

    (
        "WishCare Hair Growth Serum Roll On",
        "WishCare",
        299,
        4.4,
        2000,
        "All Hair Types",
        "Unisex",
        "Hair Fall, Hair Thinning",
        "Redensyl, Anagain, Procapil",
        "Supports hair growth"
    ),

    (
        "Love Beauty & Planet Argan Oil & Lavender Hair Serum",
        "Love Beauty & Planet",
        427,
        4.4,
        1500,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness",
        "Argan Oil, Lavender Oil",
        "Frizz-free and smooth hair"
    ),

    (
        "PLIX Flaxseed Ultra Smooth Advanced Hair Serum",
        "PLIX",
        396,
        4.3,
        1500,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Flaxseed",
        "Smooth and manageable hair"
    ),

    (
        "PLIX Hibiscus Frizz Control Hair Serum",
        "PLIX",
        451,
        4.3,
        1000,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness",
        "Hibiscus",
        "Frizz control and smoothness"
    ),

    (
        "Parachute Advansed Super Smooth Hair Serum",
        "Parachute Advansed",
        185,
        4.3,
        2000,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness",
        "Coconut Oil, Vitamin E",
        "Smooth and manageable hair"
    ),

    (
        "BBLUNT Unisex White Smoothening Hair Serum",
        "BBLUNT",
        449,
        4.3,
        2500,
        "Dry, Frizzy",
        "Unisex",
        "Frizz, Dryness, Roughness",
        "Keratin",
        "Smoothening and frizz control"
    ),

    (
        "Dove Scalp+Hair Therapy Density Boost Serum",
        "Dove",
        539,
        4.3,
        1500,
        "Thinning Hair",
        "Unisex",
        "Hair Thinning, Hair Fall",
        "Scalp Care Actives",
        "Supports fuller-looking hair"
    ),

    (
        "Streax Professional BotBrazil Acai Oil Hair Serum",
        "Streax Professional",
        750,
        4.3,
        86,
        "Chemically Treated, Dry",
        "Unisex",
        "Frizz, Damage, Dryness",
        "Acai Oil",
        "Frizz control for treated hair"
    ),

    (
        "TRESemme Silk Press Finisher Serum",
        "TRESemme",
        600,
        4.3,
        1100,
        "All Hair Types",
        "Unisex",
        "Frizz, Roughness",
        "Smoothing Actives",
        "Smooth finish and frizz control"
    )

]

# =========================================================
# DATABASE CONNECTION
# =========================================================

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# =========================================================
# ADD HAIR-SPECIFIC COLUMNS
# ONLY IF THEY DO NOT EXIST
# =========================================================

columns = [
    ("hair_type", "TEXT"),
    ("gender", "TEXT"),
    ("hair_concern", "TEXT")
]

existing_columns = [
    row[1]
    for row in cursor.execute(
        "PRAGMA table_info(products)"
    ).fetchall()
]

for column_name, column_type in columns:

    if column_name not in existing_columns:

        cursor.execute(
            f"ALTER TABLE products ADD COLUMN {column_name} {column_type}"
        )

# =========================================================
# INSERT DATA
# =========================================================

insert_query = """
INSERT INTO products (
    product_name,
    brand,
    category,
    price,
    rating,
    reviews,
    ingredients,
    product_claim,
    hair_type,
    gender,
    hair_concern
)
VALUES (?, ?, 'Hair Serum', ?, ?, ?, ?, ?, ?, ?, ?)
"""

for product in hair_serum_data:

    cursor.execute(
        insert_query,
        (
            product[0],
            product[1],
            product[2],
            product[3],
            product[4],
            product[8],
            product[9],
            product[5],
            product[6],
            product[7]
        )
    )

# =========================================================
# SAVE
# =========================================================

conn.commit()

# =========================================================
# CHECK
# =========================================================

count = cursor.execute(
    "SELECT COUNT(*) FROM products WHERE category = 'Hair Serum'"
).fetchone()[0]

print("======================================")
print("✅ Hair Serum data inserted successfully")
print("======================================")
print("Hair Serum products:", count)

conn.close()