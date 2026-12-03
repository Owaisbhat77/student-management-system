# Student Management System — Kaggle Dataset Version

A Python CLI project that manages and analyses **1,000 real student records** from a Kaggle dataset, instead of empty / hand-typed data.

## Dataset Used
**Students Performance in Exams** — Kaggle
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

- 1,000 students, 8 columns
- Columns: `gender`, `race/ethnicity`, `parental level of education`, `lunch`, `test preparation course`, `math score`, `reading score`, `writing score`
- File included in this repo: `data/StudentsPerformance.csv`

## Features
- View students (first N or all 1,000)
- Search a student by ID (1–1000)
- Add a new student (saved back to the CSV)
- Delete a student (with confirmation, saved back to the CSV)
- Auto average, grade (A+ to F) and Pass/Fail for every student
- Dataset statistics:
  - Average math / reading / writing scores
  - Class topper
  - Pass / fail count and percentage
  - Average score by gender
  - Average score by test preparation course (completed vs none)

## How to Run
```bash
cd student-management-system-kaggle
python main.py
```
No external libraries needed — only Python 3.10+ and the built-in `csv` module.

## Course Details
- Course Code: CAP460 — Fundamentals of Python
- Faculty: Isha Bhatt
- Made by: Owais Rashid, Ahrar Shafi
- Institution: Lovely Professional University (LPU)

## Concepts Used
- File handling with CSV (`csv.DictReader` / `DictWriter`)
- Functions and modular code
- Dictionaries and list comprehensions
- Basic data analysis (averages, grouping, max, percentages)
- Input validation and error handling
