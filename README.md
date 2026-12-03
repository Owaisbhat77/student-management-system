# Student Management System — Kaggle Dataset + ML + Website

A Python project that manages and analyses **1,000 real student records** from a Kaggle dataset, with a **machine learning model** and a **local website** to use it.

## How to Run the Website
```bash
pip install -r requirements.txt
python app.py
```
Then open this in your browser:
```
http://127.0.0.1:5000
```
The website runs only on your own computer (local website).

## Website Pages
- **Dashboard** — total students, average math / reading / writing scores, pass percentage, topper, test preparation effect, ML model accuracy
- **Students** — full student table with search by ID, gender or parent education
- **Add Student** — a form to enter a new student's details on the website, saved to the dataset CSV
- **ML Prediction** — a form to enter a student's details and get the predicted math score from the ML model

## ML Model
- Model: **Linear Regression** (scikit-learn)
- Task: predict a student's **math score**
- Input features: gender, race/ethnicity, parental level of education, lunch, test preparation course, reading score, writing score
- Train / test split: 80% / 20%
- **Accuracy: R2 = 0.88, average error (MAE) = 4.21 marks**
- The same prediction is also available in the CLI: `python main.py` → option 6

## Dataset Used
**Students Performance in Exams** — Kaggle
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

- 1,000 students, 8 columns
- Columns: `gender`, `race/ethnicity`, `parental level of education`, `lunch`, `test preparation course`, `math score`, `reading score`, `writing score`
- File included in this repo: `StudentsPerformance.csv`

## Project Files
```
app.py                  Local website (Flask)
main.py                 CLI version with ML prediction (option 6)
StudentsPerformance.csv Kaggle dataset (1,000 students)
requirements.txt        flask, pandas, scikit-learn
README.md
```

## Course Details
- Course Code: CAP460 — Fundamentals of Python
- Faculty: Isha Bhatt
- Made by: Owais Rashid, Ahrar Shafi
- Institution: Lovely Professional University (LPU)

## Concepts Used
- Flask website with forms (GET / POST)
- File handling with CSV, pandas DataFrames
- Machine learning: train/test split, one-hot encoding, Linear Regression, R2 and MAE evaluation
- Functions, dictionaries, list comprehensions
- Basic data analysis (averages, grouping, topper, pass/fail)
