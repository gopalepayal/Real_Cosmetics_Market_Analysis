import sqlite3
import os

# =========================================================
# DATABASE
# =========================================================

DB_PATH = os.path.join(
    "..",
    "data",
    "india_market.db"
)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# =========================================================
# REAL SOAP DATA
# =========================================================

soap_products = [

    # =====================================================
    # 1. CETAPHIL
    # =====================================================

    (
        "Cetaphil Cleansing & Moisturising Syndet Bar",
        "Cetaphil",
        "Soap",
        225,
        None,
        None,
        "Sodium Potassium Sulfosuccinate, Sodium Lauryl Sulfate, Maize Starch, Alfa Olefin Sulfonate, Aqua, Glycerol Monostearate, Cetostearyl Alcohol, Paraffin Wax, Potassium Chloride, Cocoamidopropyl Betaine, Decyl Glucoside, Butyrospermum Parkii, Fragrance, Dimethicone",
        "Dry to Normal, Sensitive Skin",
        "All Skin Tones",
        "Dryness, Sensitivity, Roughness, Dehydration",
        "Gentle cleansing and moisturising",
        "https://www.cetaphil.in/products/cleansers/cetaphil-cleansing-%26-moisturising-syndet-bar/8904027303422.html",
        "Face & Body Soap"
    ),

    # =====================================================
    # 2. THE BODY SHOP - SHEA
    # =====================================================

    (
        "Shea Cleansing Face & Body Bar",
        "The Body Shop",
        "Soap",
        305,
        4.5,
        40,
        "Shea Butter",
        "All Skin Types",
        "All Skin Tones",
        "Dryness, Sensitivity",
        "Cleansing and nourishing",
        "https://www.thebodyshop.in/body/soaps/shea-cleansing-face-and-body-bar-100g/p/p108005",
        "Face & Body Soap"
    ),

    # =====================================================
    # 3. THE BODY SHOP - OLIVE
    # =====================================================

    (
        "Olive Cleansing Face & Body Bar",
        "The Body Shop",
        "Soap",
        445,
        4.0,
        24,
        "Olive Oil",
        "All Skin Types",
        "All Skin Tones",
        "Dryness, Dehydration",
        "Refreshing and cleansing",
        "https://www.thebodyshop.in/range/olive/olive-cleansing-face-and-body-bar-100g/p/p108006",
        "Face & Body Soap"
    ),

    # =====================================================
    # 4. THE BODY SHOP - SATSUMA
    # =====================================================

    (
        "Satsuma Cleansing Face & Body Bar",
        "The Body Shop",
        "Soap",
        445,
        4.0,
        33,
        "Satsuma",
        "All Skin Types",
        "All Skin Tones",
        "Dullness, Dehydration",
        "Refreshing and cleansing",
        "https://www.thebodyshop.in/face/new-in/satsuma-cleansing-face-and-body-bar-100g/p/p108007",
        "Face & Body Soap"
    ),

    # =====================================================
    # 5. THE BODY SHOP - BRITISH ROSE
    # =====================================================

    (
        "British Rose Cleansing Face & Body Bar",
        "The Body Shop",
        "Soap",
        445,
        4.0,
        37,
        "British Rose",
        "All Skin Types",
        "All Skin Tones",
        "Dryness, Dullness",
        "Refreshing and cleansing",
        "https://www.thebodyshop.in/british-rose-cleansing-face-and-body-bar-100g/p/p108008",
        "Face & Body Soap"
    ),

    # =====================================================
    # 6. BRILLARE - MINT & COCONUT
    # =====================================================

    (
        "Mint & Coconut Bathing Bar",
        "Brillare",
        "Soap",
        195,
        None,
        None,
        "Mint, Coconut, Aloe Vera",
        "All Skin Types",
        "All Skin Tones",
        "Dryness, Dehydration",
        "Moisturising and hydrating body soap",
        "https://www.brillare.co.in/products/mint-coconut-bathing-bar",
        "Body Soap"
    ),

    # =====================================================
    # 7. BRILLARE - COFFEE & COCONUT
    # =====================================================

    (
        "Coffee & Coconut Bathing Bar",
        "Brillare",
        "Soap",
        195,
        None,
        None,
        "Coffee, Coconut, Aloe Vera, Castor Oil",
        "All Skin Types",
        "All Skin Tones",
        "Dullness, Uneven Texture, Dryness, Dehydration",
        "Exfoliating, moisturising and hydrating body soap",
        "https://www.brillare.co.in/collections/soap/products/coffee-coconut-bathing-bar",
        "Body Soap"
    ),

    # =====================================================
    # 8. FIXDERMA - EPIFAGER
    # =====================================================

    (
        "Epifager Soap",
        "Fixderma",
        "Soap",
        140,
        None,
        107,
        "Kojic Acid, Glutathione, Virgin Coconut Oil",
        "All Skin Types",
        "All Skin Tones",
        "Pigmentation, Melasma, Tan, Uneven Texture, Dark Spots",
        "Brightening and pigmentation care",
        "https://www.fixderma.com/products/epifager-soap",
        "Face & Body Soap"
    ),

    # =====================================================
    # 9. FIXDERMA - SALYZAP
    # =====================================================

    (
        "Salyzap Soap",
        "Fixderma",
        "Soap",
        280,
        4.0,
        20,
        "Salicylic Acid, Triclosan, Tea Tree Oil, Vitamin E",
        "Acne-Prone Skin, Sensitive Skin",
        "All Skin Tones",
        "Acne, Blackheads, Whiteheads, Oiliness, Redness",
        "Anti-acne cleansing and sebum control",
        "https://www.fixderma.com/products/salyzap-soap-for-acne-prone-skin",
        "Face Soap"
    ),

    # =====================================================
    # 10. DERMADEW ACNE SOAP
    # =====================================================

    (
        "Dermadew Acne Soap",
        "Dermadew",
        "Soap",
        209,
        4.0,
        4,
        "Triclosan, Ethyl Lactate, Salicylic Acid, Zinc PCA, Willow Extract, Tea Tree Oil, Aloe Vera, Olive Extract, Manuka Concentrate, Glycerin",
        "Acne-Prone Skin, Oily Skin",
        "All Skin Tones",
        "Acne, Oiliness, Blackheads, Whiteheads",
        "Acne control and gentle cleansing",
        "https://www.apollopharmacy.in/medicine/otc/dermadew-acne-soap-75-gm",
        "Face & Body Soap"
    ),

    # =====================================================
    # 11. D'ACNE
    # =====================================================

    (
        "D Acne Face & Body Soap",
        "D'Acne",
        "Soap",
        None,
        None,
        None,
        "Aloe Vera Extract, Tea Tree Oil, Salicylic Acid, Zinc PCA, Manuka Concentrate, Willow Extract, Olive Extract, Triclosan, Glycerin",
        "Oily Skin, Acne-Prone Skin",
        "All Skin Tones",
        "Acne, Oiliness, Blackheads, Whiteheads, Redness",
        "Acne control, oil control and moisturising",
        "https://www.apollopharmacy.in/otc/dacne-soap-75g",
        "Face & Body Soap"
    ),

    # =====================================================
    # 12. ACNESTAR - MEDICAL SOAP
    # =====================================================

    (
        "Acnestar 2.5% Benzoyl Peroxide Soap",
        "Mankind Pharma",
        "Soap",
        101,
        4.1,
        1031,
        "Benzoyl Peroxide 2.5%, Soap Noodle Base, Perfume",
        "Acne-Prone Skin, Oily Skin",
        "All Skin Tones",
        "Acne, Blackheads, Whiteheads, Excess Oil",
        "Acne care and excess oil control",
        "https://www.1mg.com/otc/acnestar-2-5-benzoyl-peroxide-soap-for-acne-prone-skin-otc147649",
        "Medical Soap"
    ),

    # =====================================================
    # 13. CANDID KZ - MEDICAL SOAP
    # =====================================================

    (
        "Candid KZ Soap",
        "Glenmark Pharmaceuticals",
        "Soap",
        149,
        None,
        None,
        "Ketoconazole 2% w/w",
        "All Skin Types",
        "All Skin Tones",
        "Fungal Infection, Itching, Redness, Scaling",
        "Antifungal cleansing and fungal infection care",
        "https://www.1mg.com/drugs/candid-kz-soap-341697",
        "Medical Soap"
    ),

    # =====================================================
    # 14. KETOMAX - MEDICAL SOAP
    # =====================================================

    (
        "Ketomax Medicated Soap",
        "Astley Life Sciences",
        "Soap",
        102.33,
        None,
        None,
        "Ketoconazole 4% w/w, Zinc Pyrithione 2% w/w",
        "All Skin Types",
        "All Skin Tones",
        "Fungal Infection, Dandruff, Itching, Irritation",
        "Antifungal cleansing and fungal infection care",
        "https://www.1mg.com/drugs/ketomax-medicated-soap-420523",
        "Medical Soap"
    ),

    # =====================================================
    # 15. KZ PLUS - MEDICAL SOAP
    # =====================================================

    (
        "KZ Plus Medicated Soap 75 gm",
        "Hegde and Hegde Pharmaceutica",
        "Soap",
        207,
        None,
        None,
        "Ketoconazole 2% w/w",
        "All Skin Types",
        "All Skin Tones",
        "Fungal Infection, Itching, Redness, Scaling",
        "Antifungal skin cleansing",
        "https://www.1mg.com/drugs/KZ-Soap-1031279",
        "Medical Soap"
    ),

    # =====================================================
    # 16. ACNEZYL - MEDICAL SOAP
    # =====================================================

    (
        "Acnezyl Soap",
        "Wings Pharmaceuticals",
        "Soap",
        78.50,
        None,
        None,
        "Benzoyl Peroxide 2.5% w/w",
        "Acne-Prone Skin, Oily Skin",
        "All Skin Tones",
        "Acne, Blackheads, Whiteheads, Excess Oil",
        "Acne treatment and pore cleansing",
        "https://www.1mg.com/drugs/acnezyl-soap-999054",
        "Medical Soap"
    ),

    # =====================================================
    # 17. PEROBAR - MEDICAL SOAP
    # =====================================================

    (
        "Perobar 5% Cleansing Bar",
        "Perobar",
        "Soap",
        187,
        None,
        None,
        "Benzoyl Peroxide 5% w/w",
        "Acne-Prone Skin, Oily Skin",
        "All Skin Tones",
        "Acne, Blackheads, Excess Oil",
        "Acne care and antibacterial cleansing",
        "https://www.1mg.com/drugs/Perobar-Soap-59809",
        "Medical Soap"
    ),

    # =====================================================
    # 18. RINDCLEAR - MEDICAL SOAP
    # =====================================================

    (
        "Rindclear Anti Acne Soap",
        "Luscious Derma",
        "Soap",
        65.50,
        None,
        None,
        "Benzoyl Peroxide 5% w/w",
        "Acne-Prone Skin, Oily Skin",
        "All Skin Tones",
        "Acne, Blackheads, Whiteheads, Excess Oil",
        "Acne treatment and antibacterial cleansing",
        "https://www.1mg.com/drugs/rindclear-anti-acne-soap-863615",
        "Medical Soap"
    )
]

# =========================================================
# INSERT DATA
# =========================================================

for product in soap_products:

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
            product_claim,
            official_link,
            soap_usage
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        product
    )

# =========================================================
# SAVE
# =========================================================

conn.commit()
conn.close()

print()
print("Real Soap data inserted successfully.")
print("Total Soap products inserted:", len(soap_products))
print("Medical Soap products added: 7")