import requests
import sqlite3

API_URL = "https://openlibrary.org/subjects/python.json?limit=10"


response = requests.get(API_URL, timeout=15)
response.raise_for_status()
books = response.json().get("works", [])


connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

for book in books:
    title = book.get("title", "Unknown")
    authors = book.get("authors", [])
    author = authors[0].get("name", "Unknown") if authors else "Unknown"
    year = book.get("first_publish_year")

    cursor.execute(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, author, year)
    )

connection.commit()


cursor.execute("SELECT title, author, publication_year FROM books")

for row in cursor.fetchall():
    print(row)

connection.close()
