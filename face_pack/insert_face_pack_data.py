import sqlite3
import os


# ================= DATABASE =================

DB_PATH = os.path.join(
    "..",
    "data",
    "india_market.db"
)


conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()



# ================= CREATE TABLE CHECK =================

cursor.execute("""
SELECT name FROM sqlite_master
WHERE type='table'
AND name='products'
""")

if cursor.fetchone() is None:
    print("products table not found")
    conn.close()
    exit()



# ================= FACE PACK DATA =================

face_pack_products = [

(
"Ubtan Detan Face Pack",
"Mamaearth",
"Face Pack",
499,
4.3,
18000,
"Turmeric,Saffron,Kaolin Clay",
"Normal Skin",
"Detan and Brightening",
"https://mamaearth.in/"
),


(
"Coffee Clay Face Mask",
"MCaffeine",
"Face Pack",
575,
4.4,
15000,
"Coffee,Kaolin Clay,Vitamin E",
"Oily Skin",
"Detox and Tan Removal",
"https://www.mcaffeine.com/"
),


(
"D-Tan Face Pack",
"O3+",
"Face Pack",
450,
4.3,
12000,
"Aloe Vera,Orange Extract,Vitamin E",
"All Skin",
"Tan Removal and Glow",
"https://www.o3plus.com/"
),


(
"Neem Face Pack",
"Himalaya",
"Face Pack",
170,
4.2,
25000,
"Neem,Turmeric,Multani Mitti",
"Acne Prone Skin",
"Acne Control and Oil Control",
"https://himalayawellness.in/"
),


(
"Clay It Cool Clay Mask",
"Nykaa",
"Face Pack",
699,
4.5,
9000,
"Kaolin Clay,Green Tea,Charcoal",
"Oily Skin",
"Deep Cleansing and Pore Control",
"https://www.nykaa.com/"
),


(
"Green Tea Face Mask",
"Plum",
"Face Pack",
490,
4.3,
8000,
"Green Tea,Aloe Vera,Niacinamide",
"Combination Skin",
"Oil Control and Fresh Glow",
"https://plumgoodness.com/"
),


(
"Vitamin C Face Mask",
"Dot & Key",
"Face Pack",
595,
4.4,
7000,
"Vitamin C,Turmeric,Aloe Vera",
"Normal Skin",
"Brightening and Glow",
"https://www.dotandkey.com/"
)

]



# ================= INSERT =================

for product in face_pack_products:

    cursor.execute("""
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
    """, product)



conn.commit()

conn.close()


print("Face Pack data inserted successfully")