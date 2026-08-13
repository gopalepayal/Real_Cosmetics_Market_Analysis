import sqlite3
import os


def create_connection():

    db_path = os.path.join(
        os.path.dirname(__file__),
        "cosmetics.db"
    )

    conn = sqlite3.connect(db_path)

    return conn