import sqlite3
from pathlib import Path
import requests

API_URL = "https://openlibrary.org/search.json"
DB_PATH = Path(__file__).parent / "books.db"


def fetch_books(query="python programming", limit=10):
    """Fetch book records from the Open Library Search API."""
    response = requests.get(
        API_URL,
        params={
            "q": query,
            "fields": "key,title,author_name,first_publish_year",
            "limit": limit,
        },
        timeout=15,
    )
    response.raise_for_status()
    return response.json().get("docs", [])


def save_books(books, db_path=DB_PATH):
    """Create the books table if needed and insert or update book records."""
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT,
                publication_year INTEGER
            )
            """
        )

        for book in books:
            book_id = book.get("key")
            title = book.get("title")
            if not book_id or not title:
                continue

            authors = book.get("author_name") or []
            author_text = ", ".join(authors) if authors else None
            publish_year = book.get("first_publish_year")

            conn.execute(
                """
                INSERT OR REPLACE INTO books (id, title, author, publication_year)
                VALUES (?, ?, ?, ?)
                """,
                (book_id, title, author_text, publish_year),
            )


def display_books(db_path=DB_PATH):
    """Read and print all stored books from SQLite."""
    with sqlite3.connect(db_path) as conn:
        rows = conn.execute(
            "SELECT id, title, author, publication_year FROM books ORDER BY title"
        ).fetchall()

    if not rows:
        print("No books found in database.")
        return rows

    print(f"Stored {len(rows)} books:")
    for book_id, title, author, year in rows:
        author_display = author or "Unknown author"
        year_display = year if year is not None else "Unknown year"
        print(f"- {title} | {author_display} | {year_display} ({book_id})")
    return rows


if __name__ == "__main__":
    books_data = fetch_books()
    save_books(books_data)
    display_books()
