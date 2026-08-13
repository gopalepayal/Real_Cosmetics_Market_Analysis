import sqlite3
import re


db_path = "../data/india_market.db"


def clean_link(link):
    if link is None:
        return None

    # markdown link remove
    match = re.search(r"https?://[^\s\)]+", link)

    if match:
        return match.group(0)

    return link



conn = sqlite3.connect(db_path)

cursor = conn.cursor()


cursor.execute("""
SELECT product_id, official_link
FROM products
WHERE category='Moisturizer'
""")


rows = cursor.fetchall()


for product_id, link in rows:

    new_link = clean_link(link)

    cursor.execute(
        """
        UPDATE products
        SET official_link=?
        WHERE product_id=?
        """,
        (new_link, product_id)
    )


conn.commit()
conn.close()


print("Moisturizer official websites cleaned successfully")