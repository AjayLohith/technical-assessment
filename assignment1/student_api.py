from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Sample Student Scores API",
    description="Simple sample REST API serving student test scores for Assignment 1.2.",
)

# Sample dataset (created for this assessment; no external dataset was provided)
SAMPLE_STUDENTS = [
    {"name": "Rahul", "score": 85},
    {"name": "Priya", "score": 92},
    {"name": "Kiran", "score": 76},
    {"name": "Sneha", "score": 88},
    {"name": "Arjun", "score": 69},
]


@app.get("/")
def read_root():
    return {
        "message": "Sample Student Scores API is running.",
        "endpoints": ["/students", "/students/{name}"],
    }


@app.get("/students")
def get_students():
    """Return all sample student score records."""
    return SAMPLE_STUDENTS


@app.get("/students/{name}")
def get_student(name: str):
    """Return a single student's score by name (case-insensitive)."""
    for student in SAMPLE_STUDENTS:
        if student["name"].lower() == name.lower():
            return student
    raise HTTPException(status_code=404, detail=f"Student '{name}' not found.")
