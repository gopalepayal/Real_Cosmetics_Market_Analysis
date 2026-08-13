import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import create_connection

serum_products = [

(
    "10% Niacinamide Face Serum",
    "Minimalist",
    "Face Serum",
    599,
    4.5,
    32000,
    "Niacinamide,Zinc PCA",
    "Oily,Combination Skin",
    "Oil Control,Pore Minimization",
    "https://beminimalist.co/"
),

(
    "2% Salicylic Acid Face Serum",
    "Minimalist",
    "Face Serum",
    549,
    4.4,
    17000,
    "Salicylic Acid,LHA",
    "Acne Prone Skin",
    "Acne Control,Blackhead Reduction",
    "https://beminimalist.co/"
),

(
    "16% Vitamin C Face Serum",
    "Minimalist",
    "Face Serum",
    699,
    4.4,
    21000,
    "Vitamin C,Ferulic Acid",
    "All Skin Types",
    "Brightening,Dark Spot Reduction",
    "https://beminimalist.co/"
),

(
    "Multi Peptide Face Serum",
    "Minimalist",
    "Face Serum",
    699,
    4.5,
    12000,
    "Peptides,Hyaluronic Acid",
    "Dry,Mature Skin",
    "Anti Ageing,Firming",
    "https://beminimalist.co/"
),

(
    "Alpha Arbutin Face Serum",
    "Minimalist",
    "Face Serum",
    599,
    4.4,
    8000,
    "Alpha Arbutin,Hyaluronic Acid",
    "Pigmented Skin",
    "Pigmentation Reduction",
    "https://beminimalist.co/"
),

(
    "10% Niacinamide Face Serum",
    "The Derma Co",
    "Face Serum",
    599,
    4.4,
    27000,
    "Niacinamide,Zinc PCA",
    "Oily Skin",
    "Oil Control",
    "https://thedermaco.com/"
),

(
    "2% Salicylic Acid Face Serum",
    "The Derma Co",
    "Face Serum",
    549,
    4.4,
    22000,
    "Salicylic Acid,Niacinamide",
    "Acne Prone Skin",
    "Acne Treatment",
    "https://thedermaco.com/"
),

(
    "15% Vitamin C Face Serum",
    "The Derma Co",
    "Face Serum",
    699,
    4.5,
    18000,
    "Vitamin C,Ferulic Acid",
    "All Skin Types",
    "Brightening",
    "https://thedermaco.com/"
),

(
    "2% Hyaluronic Acid Face Serum",
    "The Derma Co",
    "Face Serum",
    499,
    4.3,
    12000,
    "Hyaluronic Acid,Ceramide",
    "Dry Skin",
    "Hydration",
    "https://thedermaco.com/"
),

(
    "Cica Glow Face Serum",
    "The Derma Co",
    "Face Serum",
    699,
    4.5,
    11000,
    "Cica,Panthenol",
    "Sensitive Skin",
    "Barrier Repair",
    "https://thedermaco.com/"
),
(
    "10% Niacinamide Face Serum",
    "Dot & Key",
    "Face Serum",
    595,
    4.4,
    15000,
    "Niacinamide,Hyaluronic Acid",
    "Oily,Combination Skin",
    "Pore Refining,Hydration",
    "https://www.dotandkey.com/"
),

(
    "Vitamin C + E Super Bright Face Serum",
    "Dot & Key",
    "Face Serum",
    645,
    4.5,
    16000,
    "Vitamin C,Vitamin E",
    "All Skin Types",
    "Glow,Brightening",
    "https://www.dotandkey.com/"
),

(
    "Cica Calming Face Serum",
    "Dot & Key",
    "Face Serum",
    599,
    4.3,
    9000,
    "Cica,Panthenol",
    "Sensitive Skin",
    "Calming,Barrier Repair",
    "https://www.dotandkey.com/"
),

(
    "15% Vitamin C Face Serum",
    "Plum",
    "Face Serum",
    575,
    4.5,
    22000,
    "Vitamin C,Mandarin",
    "All Skin Types",
    "Brightening",
    "https://plumgoodness.com/"
),

(
    "2% Niacinamide Face Serum",
    "Plum",
    "Face Serum",
    599,
    4.4,
    12000,
    "Niacinamide,Rice Water",
    "Oily Skin",
    "Oil Control",
    "https://plumgoodness.com/"
),

(
    "Vitamin C & Ceramide Face Serum",
    "Dr Sheth's",
    "Face Serum",
    599,
    4.5,
    9000,
    "Vitamin C,Ceramide",
    "Dry Skin",
    "Barrier Repair,Brightening",
    "https://drsheths.com/"
),

(
    "Kojic Acid Face Serum",
    "Dr Sheth's",
    "Face Serum",
    649,
    4.4,
    11000,
    "Kojic Acid,Niacinamide",
    "Pigmented Skin",
    "Pigmentation Reduction",
    "https://drsheths.com/"
),

(
    "Hydrating Face Serum",
    "Foxtale",
    "Face Serum",
    499,
    4.4,
    9000,
    "Hyaluronic Acid,Ceramide",
    "Dry Skin",
    "Deep Hydration",
    "https://foxtale.in/"
),

(
    "Acne Control Face Serum",
    "Foxtale",
    "Face Serum",
    549,
    4.4,
    8000,
    "Salicylic Acid,Niacinamide",
    "Acne Prone Skin",
    "Acne Control",
    "https://foxtale.in/"
),

(
    "Super Glow Vitamin C Face Serum",
    "Foxtale",
    "Face Serum",
    549,
    4.4,
    12000,
    "Vitamin C,Niacinamide",
    "All Skin Types",
    "Glow,Brightening",
    "https://foxtale.in/"
),
(
    "Alpha Arbutin Face Serum",
    "Pilgrim",
    "Face Serum",
    650,
    4.4,
    16000,
    "Alpha Arbutin,Niacinamide",
    "All Skin Types",
    "Dark Spots,Pigmentation",
    "https://discoverpilgrim.com/"
),

(
    "24K Gold Face Serum",
    "Pilgrim",
    "Face Serum",
    695,
    4.3,
    11000,
    "24K Gold,Vitamin C",
    "All Skin Types",
    "Glow,Firming",
    "https://discoverpilgrim.com/"
),

(
    "5% Niacinamide Face Serum",
    "Deconstruct",
    "Face Serum",
    499,
    4.4,
    9000,
    "Niacinamide,Panthenol",
    "Oily Skin",
    "Oil Control",
    "https://thedeconstruct.in/"
),

(
    "10% Vitamin C Face Serum",
    "Deconstruct",
    "Face Serum",
    599,
    4.4,
    7000,
    "Vitamin C,Ferulic Acid",
    "All Skin Types",
    "Brightening",
    "https://thedeconstruct.in/"
),

(
    "Niacinamide Face Serum",
    "Chemist At Play",
    "Face Serum",
    499,
    4.3,
    6000,
    "Niacinamide,Ceramide",
    "Combination Skin",
    "Barrier Repair",
    "https://chemistatplay.com/"
),

(
    "Exfoliating Face Serum",
    "Chemist At Play",
    "Face Serum",
    549,
    4.2,
    5500,
    "Lactic Acid,Panthenol",
    "Dull Skin",
    "Exfoliation,Skin Renewal",
    "https://chemistatplay.com/"
),

(
    "Oil Free Face Serum",
    "Re'equil",
    "Face Serum",
    595,
    4.5,
    8000,
    "Niacinamide,Salicylic Acid",
    "Oily Skin",
    "Oil Control",
    "https://www.reequil.com/"
),

(
    "Ceramide Barrier Face Serum",
    "Re'equil",
    "Face Serum",
    650,
    4.4,
    9000,
    "Ceramide,Hyaluronic Acid",
    "Dry,Sensitive Skin",
    "Barrier Repair",
    "https://www.reequil.com/"
),

(
    "Glow+ Face Serum",
    "Aqualogica",
    "Face Serum",
    549,
    4.4,
    8500,
    "Vitamin C,Coconut Water",
    "All Skin Types",
    "Glow",
    "https://aqualogica.in/"
),

(
    "Hydrating Face Serum",
    "Aqualogica",
    "Face Serum",
    499,
    4.3,
    8000,
    "Hyaluronic Acid,Vitamin C",
    "Dry Skin",
    "Hydration",
    "https://aqualogica.in/"
),

(
    "Vitamin C Face Serum",
    "Mamaearth",
    "Face Serum",
    599,
    4.3,
    30000,
    "Vitamin C,Turmeric",
    "All Skin Types",
    "Brightening",
    "https://mamaearth.in/"
),
(
    "Retinol Night Repair Face Serum",
    "Conscious Chemist",
    "Face Serum",
    799,
    4.3,
    7000,
    "Retinol,Vitamin E",
    "Mature Skin",
    "Anti Ageing,Repair",
    "https://consciouschemist.com/"
),

(
    "10% Vitamin C Face Serum",
    "Conscious Chemist",
    "Face Serum",
    699,
    4.4,
    8500,
    "Vitamin C,Ferulic Acid",
    "All Skin Types",
    "Brightening,Glow",
    "https://consciouschemist.com/"
),

(
    "Hyaluronic Acid Face Serum",
    "Suganda",
    "Face Serum",
    650,
    4.3,
    5000,
    "Hyaluronic Acid,Aloe Vera",
    "Dry Skin",
    "Hydration",
    "https://suganda.com/"
),

(
    "Niacinamide Face Serum",
    "Suganda",
    "Face Serum",
    599,
    4.4,
    6000,
    "Niacinamide,Zinc PCA",
    "Oily Skin",
    "Oil Control",
    "https://suganda.com/"
),

(
    "Hyaluronic Acid Serum",
    "Earth Rhythm",
    "Face Serum",
    795,
    4.3,
    4500,
    "Hyaluronic Acid",
    "Dry Skin",
    "Hydration",
    "https://earthrhythm.com/"
),

(
    "Vitamin C Face Serum",
    "Earth Rhythm",
    "Face Serum",
    695,
    4.3,
    5000,
    "Vitamin C,Vitamin E",
    "All Skin Types",
    "Brightening",
    "https://earthrhythm.com/"
),

(
    "12% Niacinamide Serum",
    "Fixderma",
    "Face Serum",
    599,
    4.4,
    6500,
    "Niacinamide,Zinc PCA",
    "Oily,Acne Skin",
    "Acne Control",
    "https://www.fixderma.com/"
),

(
    "Vitamin C Brightening Serum",
    "Fixderma",
    "Face Serum",
    699,
    4.3,
    5500,
    "Vitamin C,Ferulic Acid",
    "Pigmented Skin",
    "Dark Spot Reduction",
    "https://www.fixderma.com/"
),

(
    "Vitamin C Glow Serum",
    "Hyphen",
    "Face Serum",
    599,
    4.4,
    9000,
    "Vitamin C,Niacinamide",
    "All Skin Types",
    "Glow,Brightening",
    "https://www.hyphenbeauty.com/"
),

(
    "Ceramide Barrier Serum",
    "The Formularx",
    "Face Serum",
    799,
    4.5,
    4000,
    "Ceramide,Panthenol,Hyaluronic Acid",
    "Sensitive,Dry Skin",
    "Barrier Repair",
    "https://theformularx.com/"
),
(
    "Kojic Acid Face Serum",
    "Love Earth",
    "Face Serum",
    499,
    4.3,
    4000,
    "Kojic Acid,Niacinamide",
    "Pigmented Skin",
    "Dark Spot Reduction",
    "https://loveearth.in/"
),

(
    "Glow Serum",
    "SkinInspired",
    "Face Serum",
    599,
    4.2,
    3500,
    "Vitamin C,Niacinamide",
    "All Skin Types",
    "Glow,Brightening",
    "https://skinspired.in/"
),

(
    "Multi Active Face Serum",
    "The Moms Co",
    "Face Serum",
    599,
    4.3,
    6000,
    "Vitamin C,Hyaluronic Acid",
    "All Skin Types",
    "Hydration,Brightening",
    "https://themomsco.com/"
),

(
    "Hydrating Face Serum",
    "Ras Luxury Oils",
    "Face Serum",
    899,
    4.4,
    2500,
    "Hyaluronic Acid,Vitamin E",
    "Dry Skin",
    "Deep Hydration",
    "https://rasluxuryoils.com/"
),

(
    "Acne Control Face Serum",
    "Dermafique",
    "Face Serum",
    850,
    4.3,
    3000,
    "Salicylic Acid,Niacinamide",
    "Acne Prone Skin",
    "Acne Control",
    "https://www.dermafique.com/"
)

]


# -----------------------------
# INSERT DATA INTO DATABASE
# -----------------------------

conn = create_connection()

cursor = conn.cursor()


added = 0
skipped = 0


for product in serum_products:

    try:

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
            product_claim,
            website
        )

        VALUES
        (?,?,?,?,?,?,?,?,?,?)

        """,
        product
        )


        conn.commit()

        print("Added:", product[0])

        added += 1


    except Exception as e:

        print("Skipped:", product[0])

        skipped += 1



print("----------------------")
print("New Serum Products Added:", added)
print("Skipped Products:", skipped)


cursor.execute(
    "SELECT COUNT(*) FROM products WHERE category='Face Serum'"
)

total = cursor.fetchone()[0]


print("Total Face Serum Products:", total)

print("----------------------")


conn.close()