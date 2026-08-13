import sqlite3


DB_NAME = "data/india_market.db"


websites = {

    "Cetaphil":
    "https://www.cetaphil.com/",

    "Minimalist":
    "https://beminimalist.co/",

    "CeraVe":
    "https://www.cerave.com/",

    "Neutrogena":
    "https://www.neutrogena.in/",

    "Garnier":
    "https://www.garnier.in/",

    "The Derma Co":
    "https://thedermaco.com/",

    "Plum":
    "https://plumgoodness.com/",

    "Mamaearth":
    "https://mamaearth.in/",

    "Himalaya":
    "https://himalayawellness.in/",

    "Re'equil":
    "https://www.reequil.com/",

    "Dr Sheth's":
    "https://drsheths.com/",

    "Foxtale":
    "https://foxtale.in/",

    "L'Oreal Paris":
    "https://www.lorealparis.co.in/",

    "Nivea":
    "https://www.nivea.in/",

    "Simple":
    "https://www.simple.co.uk/",

    "Dot & Key":
    "https://www.dotandkey.com/",

    "WOW Skin Science":
    "https://www.wowskinscience.com/",

    "Biotique":
    "https://www.biotique.com/",

    "Lakme":
    "https://www.lakmeindia.com/",

    "Aqualogica":
    "https://aqualogica.in/"
}


conn = sqlite3.connect(DB_NAME)

cursor = conn.cursor()


updated = 0


for brand, website in websites.items():

    cursor.execute(
        """
        UPDATE products
        SET website = ?
        WHERE brand = ?
        """,
        (website, brand)
    )

    updated += cursor.rowcount



conn.commit()


print("----------------------")
print("Websites Updated:", updated)
print("----------------------")


# check data

cursor.execute(
    """
    SELECT product_name, brand, website
    FROM products
    LIMIT 10
    """
)


rows = cursor.fetchall()


print("\nSample Updated Data:\n")

for row in rows:
    print(row)


conn.close()