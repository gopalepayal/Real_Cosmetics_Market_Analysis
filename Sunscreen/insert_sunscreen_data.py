import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from database import create_connection

products = [

(
    "SPF 50 PA++++ Sunscreen",
    "Minimalist",
    "Sunscreen",
    399,
    4.5,
    35000,
    "UV Filters,Niacinamide,Vitamin E,Green Tea",
    "Oily Skin",
    "https://beminimalist.co/"
),

(
    "Ceramide Sunscreen SPF 50",
    "Minimalist",
    "Sunscreen",
    499,
    4.5,
    18000,
    "UV Filters,Ceramide,Niacinamide",
    "Dry Skin",
    "https://beminimalist.co/"
),

(
    "Light Fluid SPF 50 Sunscreen",
    "The Derma Co",
    "Sunscreen",
    499,
    4.4,
    30000,
    "UV Filters,Niacinamide,Hyaluronic Acid",
    "All Skin",
    "https://thedermaco.com/"
),

(
    "Matte Sunscreen SPF 50",
    "The Derma Co",
    "Sunscreen",
    449,
    4.4,
    15000,
    "UV Filters,Niacinamide,Zinc PCA",
    "Oily Skin",
    "https://thedermaco.com/"
),

(
    "Vitamin C + E Super Bright Sunscreen",
    "Dot & Key",
    "Sunscreen",
    495,
    4.4,
    22000,
    "UV Filters,Vitamin C,Vitamin E,Niacinamide",
    "Dull Skin",
    "https://www.dotandkey.com/"
),

(
    "Cica Glow Sunscreen SPF 50",
    "Dot & Key",
    "Sunscreen",
    495,
    4.3,
    10000,
    "UV Filters,Cica,Vitamin E",
    "Sensitive Skin",
    "https://www.dotandkey.com/"
),

(
    "Detan + Dewy Sunscreen SPF 50",
    "Aqualogica",
    "Sunscreen",
    399,
    4.5,
    28000,
    "UV Filters,Hyaluronic Acid,Vitamin C",
    "Dry Skin",
    "https://aqualogica.in/"
),

(
    "Glow+ Dewy Sunscreen",
    "Aqualogica",
    "Sunscreen",
    399,
    4.4,
    13000,
    "UV Filters,Vitamin C,Hyaluronic Acid",
    "Dry Skin",
    "https://aqualogica.in/"
),

(
    "Haldi Hyaluronic Sunscreen SPF 50",
    "Dr Sheth's",
    "Sunscreen",
    499,
    4.4,
    15000,
    "UV Filters,Turmeric,Hyaluronic Acid",
    "Sensitive Skin",
    "https://drsheths.com/"
),

(
    "Ultra Matte Sunscreen SPF 50",
    "Foxtale",
    "Sunscreen",
    399,
    4.4,
    10000,
    "UV Filters,Niacinamide,Vitamin E",
    "Oily Skin",
    "https://foxtale.in/"
),(
    "Hydragel SPF 50 Sunscreen",
    "Plum",
    "Sunscreen",
    575,
    4.4,
    14000,
    "UV Filters,Aloe Vera,Green Tea",
    "Normal Skin",
    "https://plumgoodness.com/"
),

(
    "Ultra Sheer Dry Touch SPF 50",
    "Neutrogena",
    "Sunscreen",
    650,
    4.5,
    40000,
    "Avobenzone,Homosalate,Octisalate,Octocrylene",
    "Oily Skin",
    "https://www.neutrogena.in/"
),

(
    "Oxybenzone & OMC Free Sunscreen SPF 50 PA+++",
    "Re'equil",
    "Sunscreen",
    780,
    4.5,
    18000,
    "Zinc Oxide,Titanium Dioxide,Photostable UV Filters",
    "Sensitive Skin",
    "https://www.reequil.com/"
),

(
    "Shadow SPF 50+ Gel Sunscreen",
    "Fixderma",
    "Sunscreen",
    499,
    4.3,
    12000,
    "Zinc Oxide,Titanium Dioxide",
    "Oily Skin",
    "https://fixderma.com/"
),

(
    "1% Hyaluronic Sunscreen Aqua Gel SPF 50 PA++++",
    "The Derma Co",
    "Sunscreen",
    499,
    4.4,
    168000,
    "Hyaluronic Acid,Modern UV Filters",
    "All Skin",
    "https://thedermaco.com/products/1-hyaluronic-sunscreen-aqua-gel"
),

(
    "Glow+ Dewy Gel Sunscreen SPF 50+ PA++++",
    "Aqualogica",
    "Sunscreen",
    449,
    4.5,
    190000,
    "Vitamin C,Papaya,Modern UV Filters",
    "Dry Skin",
    "https://aqualogica.in/collections/body-sunscreen"
),

(
    "Vitamin C + E Sunscreen SPF 50+ PA++++",
    "Dot & Key",
    "Sunscreen",
    595,
    4.4,
    60000,
    "Vitamin C,Vitamin E,New-Age UV Filters",
    "Normal Skin",
    "https://www.dotandkey.com/"
),

(
    "Ceramide & Vitamin C Sunscreen SPF 50+ PA++++",
    "Dr Sheth's",
    "Sunscreen",
    449,
    4.4,
    22000,
    "Ceramide,Vitamin C,Modern UV Filters",
    "Sensitive Skin",
    "https://drsheths.com/"
),

(
    "Glow Sunscreen SPF 50 PA++++",
    "Foxtale",
    "Sunscreen",
    349,
    4.3,
    18000,
    "Vitamin C,Niacinamide,Modern UV Filters",
    "Normal Skin",
    "https://foxtale.in/"
),

(
    "Gel Sunscreen SPF 50+ PA+++",
    "Deconstruct",
    "Sunscreen",
    399,
    4.3,
    25000,
    "Modern UV Filters,Vitamin E",
    "All Skin",
    "https://thedeconstruct.in/"
),(
    "UV Doux Silicone Sunscreen Gel SPF 50 PA+++",
    "UV Doux",
    "Sunscreen",
    800,
    None,
    None,
    "Zinc Oxide,Octinoxate,UV Filters",
    "Oily Skin",
    "https://www.uvdoux.com/"
),

(
    "La Shield Fisico Matte Sunscreen Gel SPF 50",
    "La Shield",
    "Sunscreen",
    699,
    None,
    None,
    "Zinc Oxide,Titanium Dioxide,Physical UV Filters",
    "Sensitive Skin",
    "https://www.lashield.com/"
),

(
    "Photostable Pro SPF 40 Sunscreen",
    "Fixderma",
    "Sunscreen",
    675,
    None,
    None,
    "Avobenzone,Octinoxate,Modern UV Filters",
    "Normal Skin",
    "https://fixderma.com/"
),

(
    "Suncros Matte Finish Soft SPF 50",
    "Suncros",
    "Sunscreen",
    650,
    None,
    None,
    "Titanium Dioxide,Zinc Oxide,UV Filters",
    "Oily Skin",
    "https://www.suncros.com/"
),

(
    "Cetaphil Sun SPF 50+ Light Gel",
    "Cetaphil",
    "Sunscreen",
    899,
    None,
    None,
    "Chemical UV Filters,Vitamin E,Glycerin",
    "Sensitive Skin",
    "https://www.cetaphil.in/"
),

(
    "Hydrating Sunscreen SPF 50",
    "Chemist At Play",
    "Sunscreen",
    499,
    None,
    None,
    "UV Filters,Ceramide,Hyaluronic Acid",
    "Dry Skin",
    "https://chemistatplay.com/"
),

(
    "Sun Fluid SPF 50 PA++++",
    "Conscious Chemist",
    "Sunscreen",
    499,
    None,
    None,
    "Modern UV Filters,Niacinamide,Vitamin E",
    "All Skin",
    "https://consciouschemist.com/"
),

(
    "Ultra Defence SPF 50 Sunscreen",
    "Earth Rhythm",
    "Sunscreen",
    695,
    None,
    None,
    "Zinc Oxide,Titanium Dioxide,Plant Extracts",
    "Sensitive Skin",
    "https://earthrhythm.com/"
),

(
    "Water Resistant Sunscreen SPF 50",
    "WishCare",
    "Sunscreen",
    699,
    None,
    None,
    "UV Filters,Niacinamide,Vitamin E",
    "All Skin",
    "https://wishcare.com/"
),

(
    "Invisible Sunscreen SPF 50 PA++++",
    "Pilgrim",
    "Sunscreen",
    450,
    None,
    None,
    "UV Filters,Vitamin C,Niacinamide",
    "Normal Skin",
    "https://discoverpilgrim.com/"
),(
    "Aloe Vera Sunscreen SPF 50 PA+++",
    "Mamaearth",
    "Sunscreen",
    499,
    None,
    None,
    "Aloe Vera,UV Filters,Vitamins",
    "Normal Skin",
    "https://mamaearth.in/"
),

(
    "Sunscreen SPF 50 PA++++",
    "Minimalist",
    "Sunscreen",
    399,
    None,
    None,
    "UV Filters,Vitamin B5,Vitamin E",
    "All Skin",
    "https://beminimalist.co/"
),

(
    "SPF 50 Sunscreen Lotion",
    "Plum",
    "Sunscreen",
    575,
    None,
    None,
    "Green Tea,Aloe Vera,UV Filters",
    "Normal Skin",
    "https://plumgoodness.com/"
),

(
    "Matte Finish Sunscreen SPF 50",
    "Re'equil",
    "Sunscreen",
    780,
    None,
    None,
    "UV Filters,Silicones,Vitamin E",
    "Oily Skin",
    "https://www.reequil.com/"
),

(
    "Ultra Light Sunscreen SPF 50",
    "Pilgrim",
    "Sunscreen",
    450,
    None,
    None,
    "Niacinamide,Vitamin C,UV Filters",
    "Combination Skin",
    "https://discoverpilgrim.com/"
),

(
    "Daily Defence Sunscreen SPF 50",
    "Acne UV",
    "Sunscreen",
    650,
    None,
    None,
    "UV Filters,Zinc Oxide,Niacinamide",
    "Acne Prone Skin",
    ""
),

(
    "Sunscreen Gel SPF 50 PA+++",
    "Solasafe",
    "Sunscreen",
    750,
    None,
    None,
    "Modern UV Filters,Antioxidants",
    "All Skin",
    ""
),

(
    "Mineral Sunscreen SPF 50",
    "Earth Rhythm",
    "Sunscreen",
    795,
    None,
    None,
    "Zinc Oxide,Titanium Dioxide,Plant Extracts",
    "Sensitive Skin",
    "https://earthrhythm.com/"
),

(
    "Barrier Repair Sunscreen SPF 50",
    "Deconstruct",
    "Sunscreen",
    399,
    None,
    None,
    "Ceramide,Vitamin E,UV Filters",
    "Dry Skin",
    "https://thedeconstruct.in/"
),

(
    "Hydrating Sunscreen SPF 50",
    "WishCare",
    "Sunscreen",
    699,
    None,
    None,
    "Niacinamide,Hyaluronic Acid,UV Filters",
    "Dry Skin",
    "https://wishcare.com/"
)

]


# Insert data into database

def insert_sunscreen_data():

    conn = create_connection()

    if conn is None:
        print("Database connection failed")
        return

    cursor = conn.cursor()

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
        skin_type,
        website
    )
    VALUES (?,?,?,?,?,?,?,?,?)
    """

    for product in products:
        cursor.execute(query, product)

    conn.commit()

    cursor.close()
    conn.close()

    print("Sunscreen data inserted successfully")


if __name__ == "__main__":
    insert_sunscreen_data()