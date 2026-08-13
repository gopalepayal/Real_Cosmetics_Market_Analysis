import sqlite3
import os

db_path = os.path.join(
    os.path.dirname(__file__),
    "cosmetics.db"
)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Add new columns
try:
    cursor.execute("ALTER TABLE products ADD COLUMN skin_tone TEXT")
except:
    print("skin_tone already exists")

try:
    cursor.execute("ALTER TABLE products ADD COLUMN skin_concern TEXT")
except:
    print("skin_concern already exists")

conn.commit()
conn.close()

print("Database updated successfully.")