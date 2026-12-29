import csv
import sqlite3
from pathlib import Path

CSV_PATH = Path(__file__).parent / "sample_users.csv"
DB_PATH = Path(__file__).parent / "users.db"


def import_users(file_path=CSV_PATH, db_path=DB_PATH):
    """Read user records from a CSV file and store unique users in SQLite."""
    inserted = 0

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            """
        )

        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip().lower()
                if not name or not email:
                    continue

                cursor = conn.execute(
                    """
                    INSERT OR IGNORE INTO users (name, email)
                    VALUES (?, ?)
                    """,
                    (name, email),
                )
                inserted += cursor.rowcount

        users = conn.execute(
            "SELECT id, name, email FROM users ORDER BY id"
        ).fetchall()

    return users, inserted


def display_users(users):
    """Print imported user records."""
    print(f"Total users in database: {len(users)}")
    for user_id, name, email in users:
        print(f"{user_id}. {name} <{email}>")


if __name__ == "__main__":
    all_users, newly_added = import_users()
    print(f"Newly inserted rows: {newly_added}")
    display_users(all_users)
