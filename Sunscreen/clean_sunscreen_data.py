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


def clean_sunscreen_data():

    conn = create_connection()

    if conn is None:
        print("Database connection failed")
        return

    cursor = conn.cursor()


    # Remove duplicate sunscreen products
    cursor.execute("""
        DELETE FROM products
        WHERE product_id NOT IN
        (
            SELECT MIN(product_id)
            FROM products
            WHERE category='Sunscreen'
            GROUP BY product_name, brand
        )
        AND category='Sunscreen'
    """)


    # Clean website links
    cursor.execute("""
        SELECT product_id, website
        FROM products
        WHERE category='Sunscreen'
    """)

    rows = cursor.fetchall()


    for row in rows:

        product_id = row[0]
        website = row[1]

        if website:

            clean_url = website

            clean_url = clean_url.replace("[", "")
            clean_url = clean_url.replace("]", "")
            clean_url = clean_url.replace("(", "")
            clean_url = clean_url.replace(")", "")

            if "https://" in clean_url:
                clean_url = clean_url[
                    clean_url.find("https://"):
                ]

            cursor.execute(
                """
                UPDATE products
                SET website=?
                WHERE product_id=?
                """,
                (clean_url, product_id)
            )


    conn.commit()

    cursor.close()
    conn.close()

    print("Sunscreen data cleaned successfully")


if __name__ == "__main__":
    clean_sunscreen_data()