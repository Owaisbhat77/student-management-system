import csv
import os

_BASE = os.path.dirname(__file__)
DATA_FILE = os.path.join(_BASE, "data", "StudentsPerformance.csv")
if not os.path.exists(DATA_FILE):
    DATA_FILE = os.path.join(_BASE, "StudentsPerformance.csv")
FIELDNAMES = [
    "gender", "race/ethnicity", "parental level of education", "lunch",
    "test preparation course", "math score", "reading score", "writing score",
]


def load_students():
    students = []
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            students.append({
                "id": i,
                "gender": row["gender"],
                "group": row["race/ethnicity"],
                "parent_education": row["parental level of education"],
                "lunch": row["lunch"],
                "prep_course": row["test preparation course"],
                "math": int(row["math score"]),
                "reading": int(row["reading score"]),
                "writing": int(row["writing score"]),
            })
    return students


def save_students(students):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for s in students:
            writer.writerow({
                "gender": s["gender"],
                "race/ethnicity": s["group"],
                "parental level of education": s["parent_education"],
                "lunch": s["lunch"],
                "test preparation course": s["prep_course"],
                "math score": s["math"],
                "reading score": s["reading"],
                "writing score": s["writing"],
            })


def average(s):
    return (s["math"] + s["reading"] + s["writing"]) / 3


def grade(avg):
    if avg >= 90:
        return "A+"
    if avg >= 80:
        return "A"
    if avg >= 70:
        return "B"
    if avg >= 60:
        return "C"
    if avg >= 50:
        return "D"
    return "F"


def result(s):
    return "Pass" if average(s) >= 40 else "Fail"


def show(s):
    print(
        f"ID: {s['id']} | {s['gender']} | {s['group']} | Parent Edu: {s['parent_education']} | "
        f"Prep: {s['prep_course']} | Math: {s['math']} | Reading: {s['reading']} | "
        f"Writing: {s['writing']} | Avg: {average(s):.1f} | Grade: {grade(average(s))} | {result(s)}"
    )


def view_students(students):
    try:
        n = int(input("How many students to show? (0 = all): ").strip())
    except ValueError:
        n = 10
    rows = students if n == 0 else students[:n]
    for s in rows:
        show(s)
    print(f"\nShowing {len(rows)} of {len(students)} students.")


def search_student(students):
    try:
        student_id = int(input("Enter student ID (1-1000): ").strip())
    except ValueError:
        print("Please enter a valid ID.")
        return
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        show(student)
    else:
        print("Student not found.")


def add_student(students):
    print("\n--- Add New Student ---")
    gender = input("Gender (male/female): ").strip().lower()
    group = input("Group (group A/B/C/D/E): ").strip()
    parent_education = input("Parental level of education: ").strip()
    lunch = input("Lunch (standard / free/reduced): ").strip()
    prep_course = input("Test preparation course (completed/none): ").strip().lower()
    try:
        math = int(input("Math score (0-100): "))
        reading = int(input("Reading score (0-100): "))
        writing = int(input("Writing score (0-100): "))
    except ValueError:
        print("Scores must be numbers.")
        return
    if not all(0 <= x <= 100 for x in (math, reading, writing)):
        print("Scores must be between 0 and 100.")
        return

    student = {
        "id": max(s["id"] for s in students) + 1,
        "gender": gender, "group": group, "parent_education": parent_education,
        "lunch": lunch, "prep_course": prep_course,
        "math": math, "reading": reading, "writing": writing,
    }
    students.append(student)
    save_students(students)
    print(f"Student added with ID {student['id']}.")
    show(student)


def delete_student(students):
    try:
        student_id = int(input("Enter student ID to delete: ").strip())
    except ValueError:
        print("Please enter a valid ID.")
        return
    student = next((s for s in students if s["id"] == student_id), None)
    if not student:
        print("Student not found.")
        return
    if input(f"Delete student ID {student_id}? (y/n): ").strip().lower() == "y":
        students.remove(student)
        save_students(students)
        print("Student deleted.")
    else:
        print("Cancelled.")


def statistics(students):
    n = len(students)
    print("\n--- Dataset Statistics ---")
    print(f"Total students: {n}")
    print(f"Average math score:    {sum(s['math'] for s in students) / n:.2f}")
    print(f"Average reading score: {sum(s['reading'] for s in students) / n:.2f}")
    print(f"Average writing score: {sum(s['writing'] for s in students) / n:.2f}")

    topper = max(students, key=average)
    print(f"\nTopper: ID {topper['id']} with average {average(topper):.1f} "
          f"(Math {topper['math']}, Reading {topper['reading']}, Writing {topper['writing']})")

    passed = sum(1 for s in students if result(s) == "Pass")
    print(f"Pass: {passed} ({passed / n * 100:.1f}%) | Fail: {n - passed} ({(n - passed) / n * 100:.1f}%)")

    for gender in ("female", "male"):
        rows = [s for s in students if s["gender"] == gender]
        print(f"Average ({gender}): {sum(average(s) for s in rows) / len(rows):.2f}  ({len(rows)} students)")

    for prep in ("completed", "none"):
        rows = [s for s in students if s["prep_course"] == prep]
        print(f"Average (test prep {prep}): {sum(average(s) for s in rows) / len(rows):.2f}  ({len(rows)} students)")


def predict_math_score():
    import pandas as pd
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import OneHotEncoder
    from sklearn.compose import ColumnTransformer
    from sklearn.pipeline import Pipeline
    from sklearn.metrics import mean_absolute_error, r2_score

    df = pd.read_csv(DATA_FILE)
    cat = ["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course"]
    features = cat + ["reading score", "writing score"]
    x_train, x_test, y_train, y_test = train_test_split(df[features], df["math score"], test_size=0.2, random_state=42)
    pre = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat)], remainder="passthrough")
    model = Pipeline([("pre", pre), ("lr", LinearRegression())])
    model.fit(x_train, y_train)
    pred = model.predict(x_test)
    print("\n--- ML Model: Linear Regression ---")
    print(f"Model R2 score: {r2_score(y_test, pred):.3f}")
    print(f"Average error: {mean_absolute_error(y_test, pred):.2f} marks")
    print("\nEnter student details to predict math score:")
    data = pd.DataFrame([{
        "gender": input("Gender (male/female): ").strip().lower(),
        "race/ethnicity": input("Group (group A/B/C/D/E): ").strip(),
        "parental level of education": input("Parental level of education: ").strip(),
        "lunch": input("Lunch (standard / free/reduced): ").strip(),
        "test preparation course": input("Test preparation course (completed/none): ").strip().lower(),
        "reading score": int(input("Reading score (0-100): ")),
        "writing score": int(input("Writing score (0-100): ")),
    }])
    math_pred = max(0, min(100, round(float(model.predict(data)[0]), 1)))
    avg = (math_pred + data["reading score"][0] + data["writing score"][0]) / 3
    print(f"Predicted Math Score: {math_pred}")
    print(f"Predicted Average: {avg:.1f} | Grade: {grade(avg)} | {'Pass' if avg >= 40 else 'Fail'}")


def show_menu():
    print("\n===== Student Management System (Kaggle Dataset) =====")
    print("1. View Students")
    print("2. Search Student by ID")
    print("3. Add Student")
    print("4. Delete Student")
    print("5. Dataset Statistics (averages, topper, pass/fail)")
    print("6. Predict Math Score (ML Model)")
    print("7. Exit")


def main():
    students = load_students()
    print(f"Loaded {len(students)} students from the Kaggle dataset.")
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            view_students(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            add_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            statistics(students)
        elif choice == "6":
            predict_math_score()
        elif choice == "7":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1-7.")


if __name__ == "__main__":
    main()
