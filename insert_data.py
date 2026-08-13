import sqlite3


DB_NAME = "data/india_market.db"


products = [

    # Minimalist

    (
        "Salicylic Acid + LHA 2% Cleanser",
        "Minimalist",
        "Face Wash",
        299,
        4.5,
        12000,
        "Salicylic Acid,LHA,Zinc PCA"
    ),

    (
        "Aquaporin Booster 5% Cleanser",
        "Minimalist",
        "Face Wash",
        299,
        4.4,
        8000,
        "Aquaporin,Hyaluronic Acid,Glycerin"
    ),

    (
        "Ceramide + Vitamin B5 Cleanser",
        "Minimalist",
        "Face Wash",
        299,
        4.5,
        7000,
        "Ceramide,Vitamin B5,Panthenol"
    ),


    # The Derma Co

    (
        "1% Salicylic Acid Gel Face Wash",
        "The Derma Co",
        "Face Wash",
        249,
        4.4,
        18000,
        "Salicylic Acid,Zinc PCA,Tea Tree"
    ),

    (
        "Cica Calming Acne Clearing Face Wash",
        "The Derma Co",
        "Face Wash",
        299,
        4.3,
        9000,
        "Cica,Centella,Niacinamide"
    ),

    (
        "Vitamin C Face Wash",
        "The Derma Co",
        "Face Wash",
        299,
        4.3,
        7000,
        "Vitamin C,Niacinamide,Aloe Vera"
    ),


    # Re'equil

    (
        "Oil Control Face Wash",
        "Re'equil",
        "Face Wash",
        350,
        4.4,
        10000,
        "Zinc PCA,Salicylic Acid,Green Tea"
    ),

    (
        "Ceramide & Hyaluronic Acid Cleanser",
        "Re'equil",
        "Face Wash",
        350,
        4.3,
        6000,
        "Ceramide,Hyaluronic Acid"
    ),


    # Dr Sheth's

    (
        "Neem & Salicylic Acid Face Wash",
        "Dr Sheth's",
        "Face Wash",
        299,
        4.4,
        9000,
        "Neem,Salicylic Acid,Niacinamide"
    ),

    (
        "Ceramide & Vitamin C Cleanser",
        "Dr Sheth's",
        "Face Wash",
        299,
        4.3,
        5000,
        "Ceramide,Vitamin C,Vitamin E"
    ),


    # Foxtale

    (
        "Acne Control Cleanser",
        "Foxtale",
        "Face Wash",
        349,
        4.3,
        7000,
        "Salicylic Acid,Niacinamide,Zinc"
    ),

    (
        "Vitamin C Brightening Cleanser",
        "Foxtale",
        "Face Wash",
        349,
        4.2,
        5000,
        "Vitamin C,Licorice,Aloe Vera"
    )

]



def insert_products():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    added = 0
    skipped = 0


    for product in products:


        cursor.execute(
            """
            SELECT *
            FROM products
            WHERE product_name = ?
            """,
            (product[0],)
        )


        exists = cursor.fetchone()


        if exists:

            print("Skipped:", product[0])
            skipped += 1


        else:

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
                ingredients
                )

                VALUES (?,?,?,?,?,?,?)

                """,
                product
            )


            print("Added:", product[0])

            added += 1



    conn.commit()


    print("\n----------------------")
    print("New Products Added:", added)
    print("Skipped Products:", skipped)
    print("----------------------")


    cursor.execute(
        """
        SELECT COUNT(*)
        FROM products
        """
    )


    total = cursor.fetchone()[0]


    print("Total Products in Database:", total)


    conn.close()



if __name__ == "__main__":

    insert_products()