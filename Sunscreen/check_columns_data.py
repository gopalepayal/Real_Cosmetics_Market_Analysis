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

cursor.execute("PRAGMA table_info(products)")

columns = cursor.fetchall()

for col in columns:
    print(col)

cursor.close()
conn.close()