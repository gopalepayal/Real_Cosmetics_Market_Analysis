import sqlite3
import os


# =========================================================
# DATABASE PATH
# =========================================================

DB_PATH = os.path.join(
    "..",
    "data",
    "india_market.db"
)


# =========================================================
# CONNECT DATABASE
# =========================================================

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()


# =========================================================
# ADD SOAP USAGE COLUMN
# =========================================================

cursor.execute(
    "PRAGMA table_info(products)"
)

columns = [
    row[1]
    for row in cursor.fetchall()
]


if "soap_usage" not in columns:

    cursor.execute(
        """
        ALTER TABLE products
        ADD COLUMN soap_usage TEXT
        """
    )

    print(
        "soap_usage column added successfully"
    )

else:

    print(
        "soap_usage column already exists"
    )


# =========================================================
# CHECK OTHER REQUIRED COLUMNS
# =========================================================

required_columns = {

    "skin_type": "TEXT",

    "skin_tone": "TEXT",

    "skin_concern": "TEXT"

}


for column, data_type in required_columns.items():

    cursor.execute(
        "PRAGMA table_info(products)"
    )

    existing_columns = [

        row[1]

        for row in cursor.fetchall()

    ]


    if column not in existing_columns:

        cursor.execute(
            f"""
            ALTER TABLE products
            ADD COLUMN {column} {data_type}
            """
        )

        print(
            f"{column} column added successfully"
        )

    else:

        print(
            f"{column} column already exists"
        )


# =========================================================
# SAVE
# =========================================================

conn.commit()

conn.close()


print()
print(
    "Soap database setup completed successfully."
)