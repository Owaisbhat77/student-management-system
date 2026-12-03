# Student Management System

A simple Python CLI project to manage student records — add, view, search, update, and delete students. Data is saved permanently in a JSON file, so records stay even after you close the program.

## Features
- Add a new student (auto-generated ID, auto grade from marks)
- View all students
- Search by ID or name
- Update any student's details
- Delete a student with confirmation
- Persistent storage in `students.json`
- Input validation for age, marks (0–100), and empty names

## Project Structure
```
student-management-system/
├── main.py        # Menu and all CRUD operations
├── student.py     # Student model + grade calculation
├── storage.py     # Load / save students.json
├── students.json  # Data file (created automatically on first add)
└── README.md
```

## How to Run
```bash
cd student-management-system
python main.py
```

No external libraries needed — only Python 3.10+.

## Example
```
===== Student Management System =====
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
Enter your choice (1-6): 1

--- Add New Student ---
Enter name: Ali Khan
Enter age: 20
Enter marks (0-100): 88
Enter course: B.Tech CSE
Enter email: ali@example.com
Enter phone: 9876543210
Student added successfully with ID 1.
```

## Concepts Used
- Classes and dataclasses
- File handling (JSON read/write)
- Functions and modular code
- Input validation and error handling
- List comprehensions and searching
