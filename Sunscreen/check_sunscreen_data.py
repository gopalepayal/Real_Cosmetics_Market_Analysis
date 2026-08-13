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


conn = create_connection()

cursor = conn.cursor()

cursor.execute("SELECT * FROM products WHERE category='Sunscreen'")

data = cursor.fetchall()

for row in data:
    print(row)

print("Total Sunscreen Products:", len(data))

cursor.close()
conn.close()