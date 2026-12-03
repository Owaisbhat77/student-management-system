"""JSON storage layer - saves and loads students from students.json"""

import json
import os

from student import Student

DATA_FILE = os.path.join(os.path.dirname(__file__), "students.json")


def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [Student.from_dict(item) for item in data]
    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        print("Warning: students.json is corrupted, starting with an empty list.")
        return []


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in students], f, indent=4)
