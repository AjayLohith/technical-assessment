# Technical Assessment — Ajay Lohith Kulla

Local implementation, written answers, diagrams, sample datasets, and tests for the technical assessment.

## Project Structure

```text
D:\Technical Assessment\
├── README.md
├── ASSIGNMENT_ANSWERS.md          # Complete written answers for Assignments 1, 2, and 3
├── assignment1/
│   ├── books_fetcher.py           # 1.1: Open Library API -> SQLite (books.db)
│   ├── student_api.py             # 1.2: FastAPI REST API serving sample student scores
│   ├── student_analysis.py        # 1.2: Fetches /students, computes stats, saves student_scores.png
│   ├── student_scores.png         # Generated bar chart from local API run
│   ├── import_users.py            # 1.3: CSV -> SQLite (users.db) with email deduplication
│   ├── sample_users.csv           # Sample dataset (no external CSV was provided)
│   ├── sample_books.json          # Sample Open Library-shaped payload for offline testing
│   └── users.db                   # Generated SQLite database from import_users.py run
└── tests/
    └── test_assignment1.py        # Pytest suite covering all Assignment 1 modules
```

## Prerequisites

- **Python**: Verified on Python 3.14.2
- **Installed packages used**:
  - `requests` (2.34.2)
  - `fastapi` (0.141.1)
  - `uvicorn` (0.51.0)
  - `matplotlib` (3.10.8)
  - `pytest` (9.1.1) and `httpx` (0.28.1) for `FastAPI TestClient`
- **Built-in Python modules used**: `sqlite3`, `csv`, `json`, `pathlib`

No additional packages were installed or downloaded.

## How to Run

### 1.1 Open Library Book Fetcher (requires internet access)

```powershell
python assignment1/books_fetcher.py
```

Fetches up to 10 books for `"python programming"` from `https://openlibrary.org/search.json`, stores them in `assignment1/books.db`, and prints the stored records.

### 1.2 Student Scores API & Visualization

Start the FastAPI server in one terminal:

```powershell
python -m uvicorn assignment1.student_api:app --host 127.0.0.1 --port 8000
```

Available endpoints:
- `GET /` — API status and available routes
- `GET /students` — Returns all sample student scores
- `GET /students/{name}` — Returns a single student's score (case-insensitive)

In a second terminal, run the analysis and chart script:

```powershell
python assignment1/student_analysis.py
```

This prints summary statistics and saves the bar chart to `assignment1/student_scores.png`.

### 1.3 CSV to SQLite User Import

```powershell
python assignment1/import_users.py
```

Reads `assignment1/sample_users.csv`, normalizes whitespace and email casing, inserts unique users into `assignment1/users.db`, and prints all stored rows.

### Run Automated Tests

```powershell
python -m pytest -v
```

## Verified Results

All local checks were executed against the files in this folder:

1. **Automated test suite (`python -m pytest -v`)**:
   - **Result**: `5 passed, 1 warning in 6.26s`
   - Verified `save_books` / `display_books` idempotency using `sample_books.json`, `fetch_books` with mocked `requests.get`, all `student_api.py` endpoints (`/`, `/students`, `/students/priya`, 404 on unknown), `analyze_and_plot` statistics and PNG generation, and `import_users` email normalization and deduplication.
2. **CSV import (`python assignment1/import_users.py`)**:
   - **Result**: Exit code `0`, `Newly inserted rows: 4`, `Total users in database: 4` (`Rahul`, `Priya`, `Kiran`, `Sneha`).
3. **Student Scores API + Analysis (live local Uvicorn + `student_analysis.py`)**:
   - **Result**: Exit code `0`, `GET /students HTTP/1.1 200 OK`
   - Console output:
     - `Total students: 5`
     - `Average score: 82.00 / 100`
     - `Highest score: 92 (Priya)`
     - `Lowest score: 69 (Arjun)`
     - `Above average: 3, Below average: 2`
   - Generated `assignment1/student_scores.png`.

## Gaps & Items to Review Before Submission

- **Offline API check for `books_fetcher.py`**: The live `https://openlibrary.org/search.json` request was not executed because the test environment has no external network access. Run `python assignment1/books_fetcher.py` on an internet-connected machine to verify live API output.
- **Sample data**: Both `assignment1/sample_users.csv` and `SAMPLE_STUDENTS` in `assignment1/student_api.py` are clearly labelled sample datasets because no external datasets or API endpoints were provided in the prompt.
- **Self-assessment ratings (Assignment 2.1)**: The A/A/B/B ratings in `ASSIGNMENT_ANSWERS.md` are carried over from `D:\Technical Assessment - source draft.txt`. Please review and adjust them if needed so they reflect your own honest self-assessment.
