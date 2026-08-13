import sqlite3
import os


DB_PATH = "../data/india_market.db"


def insert_moisturizer_data():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    products = [

        (
            "Ceramide & Moisture Boost Moisturizer",
            "Minimalist",
            "Moisturizer",
            349,
            4.5,
            28000,
            "Ceramide,Niacinamide,Panthenol",
            "Dry Skin",
            "Barrier Repair and Deep Hydration",
            "https://beminimalist.co/"
        ),

        (
            "Hyaluronic Acid Aqua Gel Moisturizer",
            "The Derma Co",
            "Moisturizer",
            499,
            4.4,
            25000,
            "Hyaluronic Acid,Niacinamide,Glycerin",
            "All Skin",
            "Hydration and Skin Plumping",
            "https://thedermaco.com/"
        ),

        (
            "72 HR Hydrating Gel Moisturizer",
            "Dot & Key",
            "Moisturizer",
            395,
            4.4,
            22000,
            "Hyaluronic Acid,Blueberry,Niacinamide",
            "Dry Skin",
            "Long Lasting Hydration",
            "https://www.dotandkey.com/"
        ),

        (
            "Green Tea Oil Free Moisturizer",
            "Plum",
            "Moisturizer",
            470,
            4.3,
            18000,
            "Green Tea,Glycerin,Aloe Vera",
            "Oily Skin",
            "Oil Control and Hydration",
            "https://plumgoodness.com/"
        ),

        (
            "Ceramide & Vitamin C Moisturizer",
            "Dr Sheth's",
            "Moisturizer",
            499,
            4.4,
            15000,
            "Ceramide,Vitamin C,Hyaluronic Acid",
            "Sensitive Skin",
            "Barrier Protection",
            "https://drsheths.com/"
        ),

        (
            "Super Glow Moisturizer",
            "Foxtale",
            "Moisturizer",
            399,
            4.3,
            12000,
            "Niacinamide,Squalane,Vitamin C",
            "Normal Skin",
            "Glow and Brightening",
            "https://foxtale.in/"
        ),

        (
            "Oil Free Face Moisturizer",
            "Mamaearth",
            "Moisturizer",
            399,
            4.2,
            14000,
            "Aloe Vera,Glycerin,Vitamin E",
            "Oily Skin",
            "Lightweight Hydration",
            "https://mamaearth.in/"
        ),

        (
            "Squalane Glow Moisturizer",
            "Pilgrim",
            "Moisturizer",
            450,
            4.3,
            10000,
            "Squalane,Niacinamide,Hyaluronic Acid",
            "Dry Skin",
            "Nourishment and Glow",
            "https://discoverpilgrim.com/"
        ),

        (
            "Hyaluronic Moisturizer",
            "Deconstruct",
            "Moisturizer",
            399,
            4.3,
            9000,
            "Hyaluronic Acid,Ceramide,Glycerin",
            "All Skin",
            "Hydration Repair",
            "https://thedeconstruct.in/"
        ),

        (
            "Barrier Repair Moisturizer",
            "Chemist At Play",
            "Moisturizer",
            499,
            4.4,
            8000,
            "Ceramide,Niacinamide,Hyaluronic Acid",
            "Dry Skin",
            "Skin Barrier Repair",
            "https://chemistatplay.com/"
        ),

        (
            "Oil Free Moisturizer",
            "Re'equil",
            "Moisturizer",
            350,
            4.4,
            11000,
            "Ceramide,Glycerin,Vitamin E",
            "Combination Skin",
            "Oil Balance",
            "https://www.reequil.com/"
        ),

        (
            "Hydra Gel Moisturizer",
            "Aqualogica",
            "Moisturizer",
            399,
            4.5,
            20000,
            "Hyaluronic Acid,Vitamin C,Watermelon",
            "Dry Skin",
            "Hydration and Glow",
            "https://aqualogica.in/"
        ),

        (
            "Daily Hydrating Lotion",
            "Cetaphil",
            "Moisturizer",
            799,
            4.5,
            30000,
            "Glycerin,Niacinamide,Panthenol",
            "Sensitive Skin",
            "Daily Moisturization",
            "https://www.cetaphil.in/"
        ),

        (
            "Hydro Boost Water Gel",
            "Neutrogena",
            "Moisturizer",
            850,
            4.5,
            35000,
            "Hyaluronic Acid,Glycerin",
            "All Skin",
            "Water Based Hydration",
            "https://www.neutrogena.in/"
        ),

        (
            "Kind To Skin Hydrating Light Moisturizer",
            "Simple",
            "Moisturizer",
            425,
            4.4,
            12000,
            "Glycerin,Vitamin E,Pro Vitamin B5",
            "Sensitive Skin",
            "Gentle Hydration",
            "https://www.simple.co.uk/"
        )

    ]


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
    product_claim,
    official_link
    )
    VALUES (?,?,?,?,?,?,?,?,?,?)
    """


    cursor.executemany(query, products)

    conn.commit()
    conn.close()

    print("Moisturizer data inserted successfully")


if __name__ == "__main__":
    insert_moisturizer_data()