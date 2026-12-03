"""
Student Management System
-------------------------
A simple CLI project to add, view, search, update and delete student records.
Data is saved permanently in students.json

Run:  python main.py
"""

from student import Student
from storage import load_students, save_students


def get_next_id(students):
    return max((s.student_id for s in students), default=0) + 1


def add_student(students):
    print("\n--- Add New Student ---")
    name = input("Enter name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Enter age: ").strip())
        marks = float(input("Enter marks (0-100): ").strip())
    except ValueError:
        print("Age and marks must be numbers.")
        return

    if not (0 <= marks <= 100):
        print("Marks must be between 0 and 100.")
        return

    course = input("Enter course: ").strip()
    email = input("Enter email: ").strip()
    phone = input("Enter phone: ").strip()

    student = Student(
        student_id=get_next_id(students),
        name=name,
        age=age,
        course=course,
        email=email,
        phone=phone,
        marks=marks,
    )
    students.append(student)
    save_students(students)
    print(f"Student added successfully with ID {student.student_id}.")


def view_students(students):
    print("\n--- All Students ---")
    if not students:
        print("No students found.")
        return
    for s in students:
        print(s)
    print(f"\nTotal students: {len(students)}")


def search_student(students):
    print("\n--- Search Student ---")
    query = input("Enter student ID or name: ").strip().lower()
    results = [
        s for s in students
        if str(s.student_id) == query or query in s.name.lower()
    ]
    if not results:
        print("No matching student found.")
        return
    for s in results:
        print(s)


def update_student(students):
    print("\n--- Update Student ---")
    try:
        student_id = int(input("Enter student ID to update: ").strip())
    except ValueError:
        print("Please enter a valid ID.")
        return

    student = next((s for s in students if s.student_id == student_id), None)
    if not student:
        print("Student not found.")
        return

    print(f"Current: {student}")
    print("Press Enter to keep the current value.")

    name = input(f"New name [{student.name}]: ").strip()
    if name:
        student.name = name

    age_input = input(f"New age [{student.age}]: ").strip()
    if age_input:
        try:
            student.age = int(age_input)
        except ValueError:
            print("Invalid age, keeping old value.")

    course = input(f"New course [{student.course}]: ").strip()
    if course:
        student.course = course

    email = input(f"New email [{student.email}]: ").strip()
    if email:
        student.email = email

    phone = input(f"New phone [{student.phone}]: ").strip()
    if phone:
        student.phone = phone

    marks_input = input(f"New marks [{student.marks}]: ").strip()
    if marks_input:
        try:
            marks = float(marks_input)
            if 0 <= marks <= 100:
                student.marks = marks
            else:
                print("Marks must be 0-100, keeping old value.")
        except ValueError:
            print("Invalid marks, keeping old value.")

    save_students(students)
    print("Student updated successfully.")


def delete_student(students):
    print("\n--- Delete Student ---")
    try:
        student_id = int(input("Enter student ID to delete: ").strip())
    except ValueError:
        print("Please enter a valid ID.")
        return

    student = next((s for s in students if s.student_id == student_id), None)
    if not student:
        print("Student not found.")
        return

    confirm = input(f"Delete {student.name} (ID {student_id})? (y/n): ").strip().lower()
    if confirm == "y":
        students.remove(student)
        save_students(students)
        print("Student deleted successfully.")
    else:
        print("Cancelled.")


def show_menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def main():
    students = load_students()
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()
