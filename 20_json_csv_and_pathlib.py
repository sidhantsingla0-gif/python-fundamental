import csv
import json
from pathlib import Path

base_dir = Path(__file__).resolve().parent
json_path = base_dir / "temp_student.json"
csv_path = base_dir / "temp_marks.csv"

# 1. Working with JSON
student_data = {
    "name": "Sidhant",
    "course": "B.Tech CSE",
    "skills": ["Python", "OOP", "SQL"],
    "active": True,
}

# Write JSON to file
with json_path.open("w", encoding="utf-8") as f:
    json.dump(student_data, f, indent=2)

# Read JSON back
with json_path.open("r", encoding="utf-8") as f:
    loaded_student = json.load(f)

print("Loaded from JSON:", loaded_student["name"], "->", loaded_student["skills"])


# 2. Working with CSV
rows = [
    {"subject": "Python", "marks": 92},
    {"subject": "DSA", "marks": 85},
    {"subject": "DBMS", "marks": 89},
]

with csv_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["subject", "marks"])
    writer.writeheader()
    writer.writerows(rows)

with csv_path.open("r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("\nCSV records:")
    for row in reader:
        print(f"  {row['subject']}: {row['marks']}")

# Clean up temporary sample files so the folder stays neat
json_path.unlink(missing_ok=True)
csv_path.unlink(missing_ok=True)
