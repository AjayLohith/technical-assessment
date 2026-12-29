import json
from pathlib import Path
from unittest.mock import Mock, patch

from fastapi.testclient import TestClient

from assignment1.books_fetcher import display_books, fetch_books, save_books
from assignment1.import_users import import_users
from assignment1.student_analysis import analyze_and_plot
from assignment1.student_api import SAMPLE_STUDENTS, app


def test_books_save_and_display(tmp_path):
    sample_file = Path(__file__).resolve().parent.parent / "assignment1" / "sample_books.json"
    sample_docs = json.loads(sample_file.read_text(encoding="utf-8"))["docs"]

    db_file = tmp_path / "test_books.db"
    save_books(sample_docs, db_path=db_file)
    save_books(sample_docs, db_path=db_file)  # idempotent on re-run

    rows = display_books(db_path=db_file)
    assert len(rows) == 3
    titles = {row[1] for row in rows}
    assert "Learning Python" in titles
    assert "Python Cookbook" in titles


def test_fetch_books_uses_open_library_response():
    mock_response = Mock()
    mock_response.json.return_value = {"docs": [{"key": "/works/OL1W", "title": "Test Book"}]}
    mock_response.raise_for_status = Mock()

    with patch("assignment1.books_fetcher.requests.get", return_value=mock_response) as mock_get:
        docs = fetch_books(query="python", limit=1)

    assert len(docs) == 1
    assert docs[0]["title"] == "Test Book"
    mock_get.assert_called_once()


def test_student_api_endpoints():
    client = TestClient(app)

    root_res = client.get("/")
    assert root_res.status_code == 200

    list_res = client.get("/students")
    assert list_res.status_code == 200
    assert list_res.json() == SAMPLE_STUDENTS

    one_res = client.get("/students/priya")
    assert one_res.status_code == 200
    assert one_res.json() == {"name": "Priya", "score": 92}

    missing_res = client.get("/students/unknown")
    assert missing_res.status_code == 404


def test_student_analysis_creates_chart(tmp_path):
    chart_path = tmp_path / "chart.png"
    summary = analyze_and_plot(SAMPLE_STUDENTS, output_path=chart_path)

    assert summary is not None
    assert summary["average"] == 82.0
    assert summary["highest"]["name"] == "Priya"
    assert summary["lowest"]["name"] == "Arjun"
    assert summary["above_average"] == 3
    assert summary["below_average"] == 2
    assert chart_path.exists()
    assert chart_path.stat().st_size > 0


def test_import_users_deduplicates_emails(tmp_path):
    csv_file = tmp_path / "users.csv"
    csv_file.write_text(
        "name,email\n"
        "Rahul,Rahul@Example.com\n"
        "Priya,priya@example.com\n"
        "Rahul Duplicate,rahul@example.com\n"
        ",missing@example.com\n",
        encoding="utf-8",
    )
    db_file = tmp_path / "test_users.db"

    users, inserted_first = import_users(file_path=csv_file, db_path=db_file)
    assert inserted_first == 2
    assert len(users) == 2
    assert users[0][2] == "rahul@example.com"

    users_second, inserted_second = import_users(file_path=csv_file, db_path=db_file)
    assert inserted_second == 0
    assert len(users_second) == 2
