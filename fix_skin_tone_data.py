import sqlite3
import shutil
from datetime import datetime
from pathlib import Path

# ============================================================
# DATABASE PATH
# ============================================================

DB_PATH = Path("data/india_market.db")

if not DB_PATH.exists():
    print("❌ Database not found:", DB_PATH)
    exit()

# ============================================================
# BACKUP
# ============================================================

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_path = Path(f"data/india_market_backup_{timestamp}.db")

shutil.copy2(DB_PATH, backup_path)

print("✅ Database backup created:")
print(backup_path)

# ============================================================
# CONNECT
# ============================================================

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ============================================================
# SKIN TONE RULES
#
# IMPORTANT:
# Only skin_tone column will be updated.
# All other columns remain unchanged.
# ============================================================

TONE_RULES = {

    # --------------------------------------------------------
    # VERY GENTLE / HYDRATING PRODUCTS
    # --------------------------------------------------------

    "hydrating": [
        "Fair",
        "Wheatish",
        "Light Brown",
        "Medium Brown"
    ],

    # --------------------------------------------------------
    # ACNE / SALICYLIC PRODUCTS
    # --------------------------------------------------------

    "acne": [
        "Wheatish",
        "Light Brown",
        "Medium Brown",
        "Deep Brown"
    ],

    # --------------------------------------------------------
    # BRIGHTENING / VITAMIN C
    # --------------------------------------------------------

    "brightening": [
        "Very Fair",
        "Fair",
        "Wheatish",
        "Light Brown"
    ],

    # --------------------------------------------------------
    # PIGMENTATION / DARK SPOTS
    # --------------------------------------------------------

    "pigmentation": [
        "Wheatish",
        "Light Brown",
        "Medium Brown",
        "Deep Brown"
    ],

    # --------------------------------------------------------
    # SENSITIVITY / REDNESS
    # --------------------------------------------------------

    "sensitive": [
        "Very Fair",
        "Fair",
        "Wheatish",
        "Light Brown"
    ],

    # --------------------------------------------------------
    # OILY SKIN
    # --------------------------------------------------------

    "oiliness": [
        "Wheatish",
        "Light Brown",
        "Medium Brown",
        "Deep Brown"
    ],

    # --------------------------------------------------------
    # TAN / SUNSCREEN
    # --------------------------------------------------------

    "tan": [
        "Fair",
        "Wheatish",
        "Light Brown",
        "Medium Brown",
        "Deep Brown"
    ],

    # --------------------------------------------------------
    # ANTI AGEING
    # --------------------------------------------------------

    "anti_ageing": [
        "Fair",
        "Wheatish",
        "Light Brown",
        "Medium Brown",
        "Deep Brown"
    ]
}

# ============================================================
# GET PRODUCTS
# ============================================================

rows = cursor.execute("""
    SELECT product_id,
           product_name,
           category,
           ingredients,
           skin_concern
    FROM products
""").fetchall()

updated = 0

# ============================================================
# DETERMINE TONE
# ============================================================

for product_id, product_name, category, ingredients, skin_concern in rows:

    text = " ".join([
        str(product_name or ""),
        str(category or ""),
        str(ingredients or ""),
        str(skin_concern or "")
    ]).lower()

    tones = None

    # Priority 1: pigmentation / dark spots
    if (
        "pigmentation" in text
        or "dark spots" in text
        or "uneven skin tone" in text
        or "kojic" in text
        or "alpha arbutin" in text
    ):
        tones = TONE_RULES["pigmentation"]

    # Priority 2: acne
    elif (
        "acne" in text
        or "salicylic acid" in text
        or "blackheads" in text
        or "whiteheads" in text
    ):
        tones = TONE_RULES["acne"]

    # Priority 3: sensitive skin
    elif (
        "sensitivity" in text
        or "redness" in text
        or "cica" in text
        or "calming" in text
    ):
        tones = TONE_RULES["sensitive"]

    # Priority 4: tanning / sunscreen
    elif (
        category.lower() == "sunscreen"
        or "tan" in text
        or "uv filters" in text
        or "spf" in text
    ):
        tones = TONE_RULES["tan"]

    # Priority 5: oily skin
    elif (
        "oiliness" in text
        or "oil free" in text
        or "oil control" in text
        or "niacinamide" in text
        or "zinc pca" in text
    ):
        tones = TONE_RULES["oiliness"]

    # Priority 6: brightening
    elif (
        "vitamin c" in text
        or "brightening" in text
        or "glow" in text
        or "dullness" in text
    ):
        tones = TONE_RULES["brightening"]

    # Priority 7: anti-ageing
    elif (
        "retinol" in text
        or "peptide" in text
        or "wrinkles" in text
        or "fine lines" in text
    ):
        tones = TONE_RULES["anti_ageing"]

    # Priority 8: hydration
    elif (
        "dryness" in text
        or "dehydration" in text
        or "hyaluronic acid" in text
        or "ceramide" in text
        or "glycerin" in text
    ):
        tones = TONE_RULES["hydrating"]

    # --------------------------------------------------------
    # If no rule matched, keep existing value
    # --------------------------------------------------------

    if tones is None:
        continue

    new_tone = ",".join(tones)

    cursor.execute("""
        UPDATE products
        SET skin_tone = ?
        WHERE product_id = ?
    """, (new_tone, product_id))

    updated += 1

# ============================================================
# SAVE
# ============================================================

conn.commit()

# ============================================================
# VERIFY
# ============================================================

print()
print("==========================================")
print("SKIN TONE UPDATE COMPLETED")
print("==========================================")
print(f"Products updated: {updated}")

# Show sample
sample = cursor.execute("""
    SELECT product_id, product_name, category, skin_tone
    FROM products
    WHERE product_id BETWEEN 17 AND 30
""").fetchall()

print()
print("SAMPLE RESULT:")
print("------------------------------------------")

for row in sample:
    print(
        f"{row[0]} | {row[2]} | {row[1]} | {row[3]}"
    )

conn.close()

print()
print("✅ Database saved successfully.")
print("✅ Dashboard files were NOT changed.")
print("✅ Only skin_tone column was updated.")
print("==========================================")