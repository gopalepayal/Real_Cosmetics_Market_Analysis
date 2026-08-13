import sqlite3

DB_NAME = "data/india_market.db"


def clean_products():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Remove all product data
    cursor.execute("DELETE FROM products")

    conn.commit()

    # Check remaining products
    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]

    conn.close()

    print("Products removed successfully!")
    print("Remaining products:", count)


if __name__ == "__main__":
    clean_products()