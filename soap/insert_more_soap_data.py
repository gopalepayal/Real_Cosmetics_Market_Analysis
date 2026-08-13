import sqlite3


# =========================================================
# DATABASE
# =========================================================

DB_PATH = "../data/india_market.db"


# =========================================================
# ADDITIONAL SOAP PRODUCTS
# Existing 11 products will NOT be deleted.
# Duplicate products will NOT be inserted.
# =========================================================

products = [

    # ---------------- DOVE ----------------

    (
        "Dove Serum Beauty Bar - Soft Smooth Moisturised Skin",
        "Dove",
        "Soap",
        380,
        4.7,
        6900,
        "1/4 Moisturising Cream,Nutrient Serum,Glycerin",
        "All Skin Types",
        "All Skin Tones",
        "Dryness,Dehydration,Roughness",
        "Face & Body Soap",
        "Moisturising and Soft Skin",
        "https://www.dove-india.com/"
    ),

    (
        "Dove Advanced Sensitive Care Beauty Bar",
        "Dove",
        "Soap",
        94,
        4.7,
        12100,
        "Stearic Acid,Lauric Acid,Glycerin",
        "Sensitive Skin",
        "All Skin Tones",
        "Dryness,Sensitivity,Dehydration",
        "Face & Body Soap",
        "Sensitive Skin Cleansing",
        "https://www.dove-india.com/"
    ),

    (
        "Dove Cream Beauty Bar",
        "Dove",
        "Soap",
        75,
        4.7,
        10000,
        "1/4 Moisturising Cream,Glycerin,Stearic Acid",
        "Dry to Normal Skin",
        "All Skin Tones",
        "Dryness,Roughness,Dehydration",
        "Face & Body Soap",
        "Moisturising",
        "https://www.dove-india.com/"
    ),

    # ---------------- PEARS ----------------

    (
        "Pears Pure & Gentle Bathing Bar",
        "Pears",
        "Soap",
        164,
        4.7,
        22000,
        "98% Pure Glycerine,Natural Oils",
        "All Skin Types",
        "All Skin Tones",
        "Dryness,Sensitivity,Dehydration",
        "Face & Body Soap",
        "Gentle Cleansing",
        "https://www.pears.com/"
    ),

    (
        "Pears Soft & Fresh Bathing Bar",
        "Pears",
        "Soap",
        149,
        4.8,
        7400,
        "98% Pure Glycerine,Mint Extracts",
        "All Skin Types",
        "All Skin Tones",
        "Dullness,Dehydration",
        "Body Soap",
        "Freshness and Cleansing",
        "https://www.pears.com/"
    ),

    (
        "Pears Oil Clear & Glow Bathing Bar",
        "Pears",
        "Soap",
        63,
        4.8,
        1600,
        "Glycerine,Natural Oils",
        "Oily Skin",
        "All Skin Tones",
        "Oiliness,Dullness,Uneven Texture",
        "Face & Body Soap",
        "Oil Control and Glow",
        "https://www.pears.com/"
    ),

    # ---------------- MEDIMIX ----------------

    (
        "Medimix Classic Ayurvedic Soap with 18 Herbs",
        "Medimix",
        "Soap",
        48,
        4.8,
        7000,
        "18 Ayurvedic Herbs,Coconut Oil,Herbal Extracts",
        "All Skin Types",
        "All Skin Tones",
        "Acne,Oiliness,Blackheads,Dullness",
        "Face & Body Soap",
        "Ayurvedic Cleansing",
        "https://www.medimix.com/"
    ),

    (
        "Medimix Clear Glycerine Oil Balance Soap",
        "Medimix",
        "Soap",
        144,
        4.7,
        2600,
        "Glycerine,Eucalyptus Oil,Mint",
        "Oily Skin",
        "All Skin Tones",
        "Acne,Oiliness,Blackheads,Open Pores",
        "Face & Body Soap",
        "Oil Balance",
        "https://www.medimix.com/"
    ),

    # ---------------- MYSORE SANDAL ----------------

    (
        "Mysore Sandal Soap",
        "Mysore Sandal",
        "Soap",
        68,
        4.8,
        12400,
        "Sandalwood Oil,Sodium Palmate,Sodium Palm Kernelate",
        "All Skin Types",
        "All Skin Tones",
        "Dryness,Dullness,Uneven Texture",
        "Body Soap",
        "Sandalwood Cleansing",
        "https://mysoresandal.karnatakasoaps.com/"
    ),

    (
        "Mysore Sandal Gold Soap",
        "Mysore Sandal",
        "Soap",
        82,
        4.8,
        18600,
        "Sandalwood Oil,Almond Oil,Glycerin",
        "All Skin Types",
        "All Skin Tones",
        "Dryness,Dehydration,Dullness",
        "Body Soap",
        "Moisturising and Fragrance",
        "https://mysoresandal.karnatakasoaps.com/"
    ),

    # ---------------- CINTHOL ----------------

    (
        "Cinthol Lime Bath Soap",
        "Cinthol",
        "Soap",
        169,
        4.7,
        7900,
        "Glycerin,Lemon Peel Extract,Sodium Palmate",
        "All Skin Types",
        "All Skin Tones",
        "Oiliness,Dullness",
        "Body Soap",
        "Freshness and Cleansing",
        "https://www.cinthol.com/"
    ),

    (
        "Cinthol Cool Bath Soap",
        "Cinthol",
        "Soap",
        180,
        4.8,
        1900,
        "Glycerin,Menthol,Cleansing Agents",
        "All Skin Types",
        "All Skin Tones",
        "Oiliness,Dullness",
        "Body Soap",
        "Cooling and Freshness",
        "https://www.cinthol.com/"
    ),

    # ---------------- DETTOL ----------------

    (
        "Dettol Skincare Moisturizing Bathing Soap",
        "Dettol",
        "Soap",
        198,
        4.8,
        1700,
        "Glycerin,Argan Oil,Cleansing Agents",
        "Normal to Dry Skin",
        "All Skin Tones",
        "Dryness,Dehydration,Roughness",
        "Body Soap",
        "Moisturising and Cleansing",
        "https://www.dettol.co.in/"
    ),

    (
        "Dettol Original Bathing Soap",
        "Dettol",
        "Soap",
        233,
        4.7,
        1200,
        "Glycerin,Sodium Palmate,Sodium Palm Kernelate",
        "All Skin Types",
        "All Skin Tones",
        "Oiliness,Body Odour",
        "Body Soap",
        "Cleansing and Protection",
        "https://www.dettol.co.in/"
    ),

    (
        "Dettol Icy Cool Bathing Soap",
        "Dettol",
        "Soap",
        133,
        4.9,
        15700,
        "Menthol,Plant Derived Cleansers",
        "All Skin Types",
        "All Skin Tones",
        "Oiliness,Dullness",
        "Body Soap",
        "Cooling and Freshness",
        "https://www.dettol.co.in/"
    ),

    # ---------------- SANTOOR ----------------

    (
        "Santoor Sandal and Turmeric Bathing Soap",
        "Santoor",
        "Soap",
        171,
        4.8,
        23200,
        "Sandalwood,Turmeric,Glycerin",
        "All Skin Types",
        "All Skin Tones",
        "Dullness,Dryness,Uneven Texture",
        "Body Soap",
        "Moisturising and Cleansing",
        "https://www.santoor.com/"
    ),

    (
        "Santoor Sandal and Almond Milk Bathing Soap",
        "Santoor",
        "Soap",
        178,
        4.7,
        13100,
        "Sandalwood,Almond Milk,Glycerin",
        "All Skin Types",
        "All Skin Tones",
        "Dryness,Dullness,Dehydration",
        "Body Soap",
        "Softening and Moisturising",
        "https://www.santoor.com/"
    ),

    # ---------------- FIAMA ----------------

    (
        "Fiama Gel Bathing Bar Bearberry & Blackcurrant",
        "Fiama",
        "Soap",
        71,
        4.8,
        4300,
        "Bearberry Extract,Blackcurrant Extract,Skin Conditioners",
        "All Skin Types",
        "All Skin Tones",
        "Dullness,Dryness",
        "Body Soap",
        "Freshness and Soft Skin",
        "https://www.fiama.in/"
    ),

    (
        "Fiama Skin Barrier Strengthening Moisturizing Bar",
        "Fiama",
        "Soap",
        414,
        4.8,
        4500,
        "Hokkaido Milk,Skin Conditioners,Moisturising Agents",
        "Dry to Normal Skin",
        "All Skin Tones",
        "Dryness,Dehydration,Roughness",
        "Body Soap",
        "Skin Barrier and Moisturising",
        "https://www.fiama.in/"
    ),

    # ---------------- LUX ----------------

    (
        "LUX Lush Rose Glowing Bathing Soap",
        "LUX",
        "Soap",
        148,
        4.8,
        20200,
        "Rose Extract,Vitamin C,Vitamin E,Glycerin",
        "All Skin Types",
        "All Skin Tones",
        "Dullness,Uneven Texture",
        "Body Soap",
        "Glow and Fragrance",
        "https://www.lux.com/in/"
    ),

    # ---------------- NIVEA ----------------

    (
        "NIVEA Creme Soft Soap",
        "NIVEA",
        "Soap",
        110,
        4.7,
        5000,
        "Almond Oil,Glycerin,Moisturising Agents",
        "Dry to Normal Skin",
        "All Skin Tones",
        "Dryness,Dehydration,Roughness",
        "Body Soap",
        "Moisturising",
        "https://www.nivea.in/"
    ),

    # ---------------- SEBAMED ----------------

    (
        "Sebamed Cleansing Bar",
        "Sebamed",
        "Soap",
        650,
        4.6,
        1200,
        "Amino Acids,Moisturising Agents,Vitamin E",
        "Sensitive Skin",
        "All Skin Tones",
        "Sensitivity,Dryness,Redness",
        "Face & Body Soap",
        "Sensitive Skin Cleansing",
        "https://www.sebamedindia.com/"
    ),

    # ---------------- DERMATOUCH ----------------

    (
        "Dermatouch Kojic Acid 1% Soap with Glutathione",
        "Dermatouch",
        "Soap",
        153,
        4.8,
        358,
        "Kojic Acid,Glutathione",
        "All Skin Types",
        "All Skin Tones",
        "Pigmentation,Dark Spots,Tan,Uneven Skin Tone",
        "Face & Body Soap",
        "Pigmentation and Sun Damage",
        "https://dermatouch.com/"
    ),

    # ---------------- MCAFFEINE ----------------

    (
        "mCaffeine Brightening Tan Removal Soap",
        "mCaffeine",
        "Soap",
        449,
        4.6,
        300,
        "1% Kojic Acid,Glutathione",
        "All Skin Types",
        "All Skin Tones",
        "Tan,Pigmentation,Dullness,Uneven Skin Tone",
        "Face & Body Soap",
        "Tan Removal and Brightening",
        "https://www.mcaffeine.com/"
    )
]


# =========================================================
# INSERT INTO DATABASE
# =========================================================

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

inserted = 0
skipped = 0


for product in products:

    (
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
        soap_usage,
        product_claim,
        official_link
    ) = product


    # Check duplicate

    cursor.execute(
        """
        SELECT product_id
        FROM products
        WHERE product_name = ?
        AND brand = ?
        AND category = 'Soap'
        """,
        (
            product_name,
            brand
        )
    )

    exists = cursor.fetchone()


    if exists:

        skipped += 1
        continue


    # Insert product

    cursor.execute(
        """
        INSERT INTO products
        (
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
            soap_usage,
            product_claim,
            official_link
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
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
            soap_usage,
            product_claim,
            official_link
        )
    )

    inserted += 1


conn.commit()


# =========================================================
# FINAL COUNT
# =========================================================

cursor.execute(
    """
    SELECT COUNT(*)
    FROM products
    WHERE category = 'Soap'
    """
)

total = cursor.fetchone()[0]

conn.close()


print()
print("Additional Soap data inserted successfully.")
print("New products inserted:", inserted)
print("Duplicate products skipped:", skipped)
print("Total Soap products:", total)