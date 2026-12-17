import csv
import sqlite3

from pathlib import Path

CSV_FILE = Path(__file__).with_name("users.csv")
DB_FILE = Path(__file__).with_name("users.db")


connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")


try:
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()

            if name and email:
                cursor.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email)
                )

    connection.commit()
    print("CSV data imported successfully.")

except FileNotFoundError:
    print(f"{CSV_FILE} not found. Please place it in the working directory.")

cursor.execute("SELECT name, email FROM users")

for user in cursor.fetchall():
    print(user)

connection.close()
