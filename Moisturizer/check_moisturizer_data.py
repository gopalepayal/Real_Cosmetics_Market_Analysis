import sqlite3

DB_PATH = "../data/india_market.db"


def check_moisturizer_data():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM products
    WHERE category='Moisturizer'
    """)

    data = cursor.fetchall()

    for row in data:
        print(row)

    print("\nTotal Moisturizer Products:", len(data))

    conn.close()


if __name__ == "__main__":
    check_moisturizer_data()