from pathlib import Path
import matplotlib
import requests

matplotlib.use("Agg")
import matplotlib.pyplot as plt

API_URL = "http://127.0.0.1:8000/students"
OUTPUT_CHART = Path(__file__).parent / "student_scores.png"


def fetch_student_scores(api_url=API_URL):
    """Fetch student scores from the REST API."""
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    return response.json()


def analyze_and_plot(students, output_path=OUTPUT_CHART):
    """Calculate summary statistics and save a bar chart of student scores."""
    if not students:
        print("No student records found.")
        return None

    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    average = sum(scores) / len(scores)
    highest = max(students, key=lambda s: s["score"])
    lowest = min(students, key=lambda s: s["score"])
    above_avg = sum(1 for score in scores if score > average)
    below_avg = sum(1 for score in scores if score < average)

    print(f"Total students: {len(students)}")
    print(f"Average score: {average:.2f} / 100")
    print(f"Highest score: {highest['score']} ({highest['name']})")
    print(f"Lowest score: {lowest['score']} ({lowest['name']})")
    print(f"Above average: {above_avg}, Below average: {below_avg}")

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, scores, color="steelblue", edgecolor="navy", alpha=0.85)
    plt.axhline(
        average,
        color="crimson",
        linestyle="--",
        linewidth=1.5,
        label=f"Average: {average:.2f}",
    )

    for bar, score in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            score + 1.5,
            str(score),
            ha="center",
            va="bottom",
            fontsize=10,
        )

    plt.xlabel("Students")
    plt.ylabel("Test Scores")
    plt.title("Student Test Score Analysis (Sample Data)")
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    print(f"Chart saved to: {output_path}")
    return {
        "average": average,
        "highest": highest,
        "lowest": lowest,
        "above_average": above_avg,
        "below_average": below_avg,
    }


if __name__ == "__main__":
    student_data = fetch_student_scores()
    analyze_and_plot(student_data)
