import sqlite3

DB_PATH = "data/india_market.db"


def get_skin_data(category, ingredients, product_name):
    text = (
        str(category) + " " +
        str(ingredients) + " " +
        str(product_name)
    ).lower()

    concerns = []
    skin_types = []

    # -----------------------------
    # ACNE / OILY / PORES
    # -----------------------------

    if any(x in text for x in [
        "salicylic acid",
        "benzoyl peroxide",
        "acne control",
        "acne",
        "tea tree"
    ]):
        concerns.extend([
            "Acne",
            "Blackheads",
            "Whiteheads"
        ])

    if any(x in text for x in [
        "oil control",
        "oil-control",
        "zinc pca",
        "sebum"
    ]):
        concerns.append("Oiliness")
        skin_types.append("Oily Skin")

    if any(x in text for x in [
        "pore",
        "bha",
        "lactic acid",
        "glycolic acid"
    ]):
        concerns.extend([
            "Open Pores",
            "Uneven Texture"
        ])

    # -----------------------------
    # DRYNESS / DEHYDRATION
    # -----------------------------

    if any(x in text for x in [
        "hyaluronic acid",
        "hyaluronic",
        "glycerin",
        "ceramide",
        "panthenol",
        "aquaporin",
        "squalane"
    ]):
        concerns.extend([
            "Dryness",
            "Dehydration"
        ])

        skin_types.extend([
            "Dry Skin",
            "Normal Skin"
        ])

    # -----------------------------
    # SENSITIVITY / REDNESS
    # -----------------------------

    if any(x in text for x in [
        "cica",
        "centella",
        "madecassoside",
        "panthenol",
        "aloe vera",
        "oat",
        "chamomile"
    ]):
        concerns.extend([
            "Sensitivity",
            "Redness"
        ])

        skin_types.append("Sensitive Skin")

    # -----------------------------
    # DULLNESS / BRIGHTENING
    # -----------------------------

    if any(x in text for x in [
        "vitamin c",
        "ascorbic acid",
        "licorice",
        "brightening",
        "bright",
        "glow"
    ]):
        concerns.append("Dullness")

    # -----------------------------
    # PIGMENTATION / DARK SPOTS
    # -----------------------------

    if any(x in text for x in [
        "alpha arbutin",
        "kojic acid",
        "tranexamic acid",
        "azelaic acid",
        "glutathione",
        "dark spot",
        "pigmentation"
    ]):
        concerns.extend([
            "Pigmentation",
            "Dark Spots",
            "Uneven Skin Tone"
        ])

    # -----------------------------
    # TAN
    # -----------------------------

    if any(x in text for x in [
        "tan",
        "de-tan",
        "detan",
        "de tan"
    ]):
        concerns.append("Tan")

    # -----------------------------
    # ANTI-AGEING
    # -----------------------------

    if any(x in text for x in [
        "retinol",
        "retinoid",
        "peptide",
        "peptides",
        "bakuchiol",
        "anti aging",
        "anti-ageing",
        "wrinkle",
        "fine line"
    ]):
        concerns.extend([
            "Wrinkles",
            "Fine Lines"
        ])

    # -----------------------------
    # ROUGHNESS / TEXTURE
    # -----------------------------

    if any(x in text for x in [
        "rough",
        "texture",
        "exfoliating",
        "exfoliation",
        "aha",
        "bha",
        "lactic acid",
        "glycolic acid"
    ]):
        concerns.extend([
            "Roughness",
            "Uneven Texture"
        ])

    # -----------------------------
    # BODY-SPECIFIC
    # -----------------------------

    if category.lower() in [
        "soap",
        "body wash"
    ]:

        if any(x in text for x in [
            "body acne",
            "acne",
            "salicylic acid",
            "benzoyl peroxide"
        ]):
            concerns.append("Body Acne")

        if any(x in text for x in [
            "body odour",
            "body odor",
            "odour",
            "odor"
        ]):
            concerns.append("Body Odour")

        if any(x in text for x in [
            "rough",
            "bumpy",
            "urea",
            "lactic acid"
        ]):
            concerns.append("Rough/Bumpy Skin")

    # -----------------------------
    # SUNSCREEN
    # -----------------------------

    if category.lower() == "sunscreen":

        if any(x in text for x in [
            "spf",
            "uv",
            "uva",
            "uvb",
            "sunscreen"
        ]):
            concerns.append("Tan")

        if any(x in text for x in [
            "niacinamide",
            "vitamin c",
            "alpha arbutin",
            "kojic",
            "tranexamic",
            "brightening"
        ]):
            concerns.extend([
                "Pigmentation",
                "Uneven Skin Tone"
            ])

        if any(x in text for x in [
            "anti ageing",
            "anti-aging",
            "anti-ageing",
            "wrinkle",
            "peptide"
        ]):
            concerns.extend([
                "Fine Lines",
                "Wrinkles"
            ])

    # -----------------------------
    # MOISTURIZER
    # -----------------------------

    if category.lower() == "moisturizer":

        if any(x in text for x in [
            "ceramide",
            "hyaluronic acid",
            "glycerin",
            "squalane",
            "urea",
            "panthenol"
        ]):
            concerns.extend([
                "Dryness",
                "Dehydration"
            ])

        if any(x in text for x in [
            "niacinamide",
            "salicylic acid",
            "oil control",
            "oil-control"
        ]):
            concerns.append("Oiliness")

    # -----------------------------
    # FACE PACK
    # -----------------------------

    if category.lower() == "face pack":

        if any(x in text for x in [
            "brightening",
            "vitamin c",
            "turmeric",
            "ubtan",
            "saffron",
            "licorice"
        ]):
            concerns.extend([
                "Dullness",
                "Uneven Skin Tone"
            ])

        if any(x in text for x in [
            "clay",
            "charcoal",
            "multani mitti",
            "kaolin"
        ]):
            concerns.append("Oiliness")

    # -----------------------------
    # SKIN TYPE FROM PRODUCT POSITIONING
    # -----------------------------

    if any(x in text for x in [
        "oily skin",
        "oil control",
        "oil-control",
        "acne",
        "salicylic acid",
        "zinc pca"
    ]):
        skin_types.append("Oily Skin")

    if any(x in text for x in [
        "dry skin",
        "hydrating",
        "hydration",
        "moisturizing",
        "moisturising",
        "ceramide",
        "hyaluronic acid"
    ]):
        skin_types.append("Dry Skin")

    if any(x in text for x in [
        "combination skin",
        "combination"
    ]):
        skin_types.append("Combination Skin")

    # -----------------------------
    # REMOVE DUPLICATES
    # -----------------------------

    concerns = list(dict.fromkeys(concerns))
    skin_types = list(dict.fromkeys(skin_types))

    return (
        ", ".join(skin_types),
        ", ".join(concerns)
    )


def update_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            product_id,
            product_name,
            category,
            ingredients
        FROM products
    """)

    products = cursor.fetchall()

    updated = 0

    for product_id, product_name, category, ingredients in products:

        skin_type, skin_concern = get_skin_data(
            category,
            ingredients,
            product_name
        )

        cursor.execute("""
            UPDATE products
            SET
                skin_type = ?,
                skin_concern = ?
            WHERE product_id = ?
        """, (
            skin_type if skin_type else None,
            skin_concern if skin_concern else None,
            product_id
        ))

        updated += 1

    conn.commit()
    conn.close()

    print("--------------------------------")
    print("Skin data update completed")
    print("Products processed:", updated)
    print("--------------------------------")


if __name__ == "__main__":
    update_database()