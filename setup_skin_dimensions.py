import sqlite3
import os

# ================= DATABASE =================

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "data",
    "india_market.db"
)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()


# ================= SKIN TONES =================

SKIN_TONES = (
    "Very Fair,"
    "Fair,"
    "Wheatish,"
    "Light Brown,"
    "Medium Brown,"
    "Deep Brown"
)


# ================= SKIN CONCERNS =================

ALL_CONCERNS = [
    "Acne",
    "Blackheads",
    "Whiteheads",
    "Open Pores",
    "Dryness",
    "Oiliness",
    "Dullness",
    "Sensitivity",
    "Pigmentation",
    "Melasma",
    "Tan",
    "Wrinkles",
    "Fine Lines",
    "Sagging",
    "Puffy Eyes",
    "Dark Circles",
    "Uneven Texture",
    "Redness",
    "Itching",
    "Dehydration"
]


# ================= CATEGORY CONCERNS =================

CATEGORY_CONCERNS = {

    "Face Wash": [
        "Acne",
        "Blackheads",
        "Whiteheads",
        "Open Pores",
        "Oiliness",
        "Dullness",
        "Sensitivity",
        "Tan",
        "Uneven Texture",
        "Dryness"
    ],

    "Face Serum": [
        "Acne",
        "Pigmentation",
        "Dullness",
        "Fine Lines",
        "Wrinkles",
        "Dryness",
        "Dehydration",
        "Redness",
        "Sensitivity",
        "Uneven Texture",
        "Tan"
    ],

    "Sunscreen": [
        "Tan",
        "Pigmentation",
        "Melasma",
        "Dullness",
        "Fine Lines",
        "Wrinkles",
        "Redness",
        "Sensitivity",
        "Uneven Skin Tone"
    ],

    "Moisturizer": [
        "Dryness",
        "Dehydration",
        "Sensitivity",
        "Redness",
        "Uneven Texture",
        "Fine Lines",
        "Wrinkles"
    ],

    "Face Pack": [
        "Acne",
        "Blackheads",
        "Whiteheads",
        "Open Pores",
        "Oiliness",
        "Dryness",
        "Dullness",
        "Pigmentation",
        "Tan",
        "Uneven Texture",
        "Uneven Skin Tone"
    ]
}


# ================= CREATE COLUMNS IF NEEDED =================

cursor.execute(
    "PRAGMA table_info(products)"
)

columns = [
    row[1]
    for row in cursor.fetchall()
]


if "skin_tone" not in columns:

    cursor.execute(
        "ALTER TABLE products ADD COLUMN skin_tone TEXT"
    )


if "skin_concern" not in columns:

    cursor.execute(
        "ALTER TABLE products ADD COLUMN skin_concern TEXT"
    )


# ================= GET PRODUCTS =================

cursor.execute(
    """
    SELECT
        product_id,
        category,
        skin_type,
        ingredients,
        product_claim,
        skin_tone,
        skin_concern
    FROM products
    """
)

products = cursor.fetchall()


# ================= UPDATE =================

updated = 0


for product in products:

    (
        product_id,
        category,
        skin_type,
        ingredients,
        product_claim,
        existing_tone,
        existing_concern
    ) = product


    # ==========================================
    # SKIN TONE
    # ==========================================

    # Existing proper skin tone असेल तर बदलू नका

    if (
        existing_tone is None
        or str(existing_tone).strip() == ""
        or str(existing_tone) == "Not Available"
    ):

        skin_tone = SKIN_TONES

    else:

        skin_tone = existing_tone


    # ==========================================
    # SKIN CONCERN
    # ==========================================

    # Existing proper concern असेल तर बदलू नका

    if (
        existing_concern is None
        or str(existing_concern).strip() == ""
        or str(existing_concern) == "Not Available"
    ):

        concerns = CATEGORY_CONCERNS.get(
            category,
            []
        )


        # ===============================
        # SKIN TYPE BASED CONCERNS
        # ===============================

        skin_type_text = str(
            skin_type
        ).lower()


        if "oily" in skin_type_text:

            extra = [
                "Oiliness",
                "Open Pores",
                "Blackheads"
            ]

            concerns = list(
                dict.fromkeys(
                    concerns + extra
                )
            )


        elif "dry" in skin_type_text:

            extra = [
                "Dryness",
                "Dehydration",
                "Sensitivity"
            ]

            concerns = list(
                dict.fromkeys(
                    concerns + extra
                )
            )


        elif "sensitive" in skin_type_text:

            extra = [
                "Sensitivity",
                "Redness",
                "Itching"
            ]

            concerns = list(
                dict.fromkeys(
                    concerns + extra
                )
            )


        elif "acne" in skin_type_text:

            extra = [
                "Acne",
                "Blackheads",
                "Whiteheads",
                "Oiliness"
            ]

            concerns = list(
                dict.fromkeys(
                    concerns + extra
                )
            )


        elif "combination" in skin_type_text:

            extra = [
                "Oiliness",
                "Open Pores",
                "Dullness"
            ]

            concerns = list(
                dict.fromkeys(
                    concerns + extra
                )
            )


        # ==================================
        # INGREDIENT / CLAIM BASED
        # ==================================

        text = (
            str(ingredients)
            + " "
            + str(product_claim)
        ).lower()


        if (
            "vitamin c" in text
            or "brightening" in text
            or "glow" in text
        ):

            concerns.append(
                "Dullness"
            )

            concerns.append(
                "Pigmentation"
            )


        if (
            "hyaluronic" in text
            or "hydrating" in text
            or "hydration" in text
        ):

            concerns.append(
                "Dehydration"
            )

            concerns.append(
                "Dryness"
            )


        if (
            "niacinamide" in text
            or "salicylic" in text
            or "tea tree" in text
        ):

            concerns.append(
                "Acne"
            )

            concerns.append(
                "Oiliness"
            )


        if (
            "retinol" in text
            or "peptide" in text
            or "anti-aging" in text
        ):

            concerns.append(
                "Fine Lines"
            )

            concerns.append(
                "Wrinkles"
            )


        if (
            "tan" in text
            or "detan" in text
        ):

            concerns.append(
                "Tan"
            )


        if (
            "pore" in text
            or "clay" in text
        ):

            concerns.append(
                "Open Pores"
            )


        if (
            "aloe" in text
            or "centella" in text
        ):

            concerns.append(
                "Sensitivity"
            )


        # Remove duplicates

        concerns = list(
            dict.fromkeys(
                concerns
            )
        )


        skin_concern = ", ".join(
            concerns
        )


    else:

        skin_concern = existing_concern


    # ===============================
    # UPDATE DATABASE
    # ===============================

    cursor.execute(
        """
        UPDATE products
        SET
            skin_tone = ?,
            skin_concern = ?
        WHERE product_id = ?
        """,
        (
            skin_tone,
            skin_concern,
            product_id
        )
    )


    updated += 1


# ================= SAVE =================

conn.commit()


# ================= CHECK =================

cursor.execute(
    """
    SELECT
        category,
        COUNT(*) AS products,
        COUNT(skin_tone) AS tones,
        COUNT(skin_concern) AS concerns
    FROM products
    GROUP BY category
    """
)

results = cursor.fetchall()


conn.close()


# ================= OUTPUT =================

print()
print(
    "Skin dimensions updated successfully."
)

print(
    "Products updated:",
    updated
)

print()

for row in results:

    print(
        row
    )

print()

print(
    "Skin Tone:"
)

for tone in [
    "Very Fair",
    "Fair",
    "Wheatish",
    "Light Brown",
    "Medium Brown",
    "Deep Brown"
]:

    print(
        "-",
        tone
    )


print()

print(
    "Skin Concern options:"
)

for concern in ALL_CONCERNS:

    print(
        "-",
        concern
    )


print()

print(
    "All category skin dimensions completed successfully."
)