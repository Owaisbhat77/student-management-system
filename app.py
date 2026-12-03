import os
import pandas as pd
from flask import Flask, request, redirect, url_for, render_template_string
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, r2_score

app = Flask(__name__)
BASE = os.path.dirname(__file__)
FILE = os.path.join(BASE, "StudentsPerformance.csv")
if not os.path.exists(FILE):
    FILE = os.path.join(BASE, "data", "StudentsPerformance.csv")

cat_features = ["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course"]
features = cat_features + ["reading score", "writing score"]
model = None
mae = 0
r2 = 0


def load_data():
    df = pd.read_csv(FILE)
    df.insert(0, "id", range(1, len(df) + 1))
    df["average"] = (df["math score"] + df["reading score"] + df["writing score"]) / 3
    return df


def get_grade(avg):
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


def train_model():
    global model, mae, r2
    df = pd.read_csv(FILE)
    x = df[features]
    y = df["math score"]
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
    pre = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat_features)], remainder="passthrough")
    model = Pipeline([("pre", pre), ("lr", LinearRegression())])
    model.fit(x_train, y_train)
    pred = model.predict(x_test)
    mae = round(mean_absolute_error(y_test, pred), 2)
    r2 = round(r2_score(y_test, pred), 3)


train_model()

style = """
<style>
body{font-family:Arial,sans-serif;background:#f2f4f8;margin:0}
.top{background:#1f3a93;color:white;padding:18px 30px}
.top h1{margin:0;font-size:24px}
.top p{margin:4px 0 0 0;font-size:13px;opacity:.85}
.nav{background:white;padding:10px 30px;box-shadow:0 1px 4px #ccc}
.nav a{margin-right:18px;color:#1f3a93;text-decoration:none;font-weight:bold;font-size:14px}
.box{max-width:1000px;margin:25px auto;background:white;padding:25px;border-radius:8px;box-shadow:0 1px 5px #ddd}
.cards{display:flex;gap:15px;flex-wrap:wrap}
.card{flex:1;min-width:140px;background:#eef2fb;padding:15px;border-radius:8px;text-align:center}
.card h2{margin:5px 0;color:#1f3a93}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{border-bottom:1px solid #e3e3e3;padding:8px;text-align:left}
th{background:#f7f8fc}
input,select{width:100%;padding:9px;margin:5px 0 14px 0;border:1px solid #ccc;border-radius:5px;box-sizing:border-box}
button{background:#1f3a93;color:white;border:0;padding:10px 22px;border-radius:5px;cursor:pointer;font-size:14px}
.result{background:#e8f7ee;border:1px solid #9fd3ae;padding:15px;border-radius:8px;margin-top:15px}
label{font-size:13px;font-weight:bold}
</style>
"""

head = style + """
<div class="top"><h1>Student Management System</h1>
<p>Lovely Professional University | CAP460 Fundamentals of Python | Faculty: Isha Bhatt</p></div>
<div class="nav"><a href="/">Dashboard</a><a href="/students">Students</a><a href="/add">Add Student</a><a href="/predict">ML Prediction</a></div>
"""


@app.route("/")
def home():
    df = load_data()
    total = len(df)
    avg_math = round(df["math score"].mean(), 2)
    avg_read = round(df["reading score"].mean(), 2)
    avg_write = round(df["writing score"].mean(), 2)
    passed = len(df[df["average"] >= 40])
    pass_percent = round(passed / total * 100, 1)
    topper = df.loc[df["average"].idxmax()]
    prep = df.groupby("test preparation course")["average"].mean().round(2)
    html = head + f"""
    <div class="box"><h2>Dashboard</h2>
    <div class="cards">
    <div class="card"><p>Total Students</p><h2>{total}</h2></div>
    <div class="card"><p>Avg Math</p><h2>{avg_math}</h2></div>
    <div class="card"><p>Avg Reading</p><h2>{avg_read}</h2></div>
    <div class="card"><p>Avg Writing</p><h2>{avg_write}</h2></div>
    <div class="card"><p>Pass</p><h2>{pass_percent}%</h2></div>
    </div>
    <h3>Topper</h3>
    <p>Student ID {int(topper['id'])} - Average {round(topper['average'], 1)} (Math {int(topper['math score'])}, Reading {int(topper['reading score'])}, Writing {int(topper['writing score'])})</p>
    <h3>Test Preparation Effect</h3>
    <p>Completed course average: {prep.get('completed', 0)} &nbsp; | &nbsp; No course average: {prep.get('none', 0)}</p>
    <h3>ML Model</h3>
    <p>Linear Regression predicts the math score of a student. Model accuracy R2 = {r2}, average error = {mae} marks. Try it on the ML Prediction page.</p>
    </div>
    """
    return render_template_string(html)


@app.route("/students")
def students():
    df = load_data()
    q = request.args.get("q", "").strip()
    if q.isdigit():
        df = df[df["id"] == int(q)]
    elif q:
        df = df[df["gender"].str.contains(q, case=False) | df["parental level of education"].str.contains(q, case=False)]
    rows = ""
    for _, s in df.head(200).iterrows():
        rows += f"<tr><td>{int(s['id'])}</td><td>{s['gender']}</td><td>{s['race/ethnicity']}</td><td>{s['parental level of education']}</td><td>{s['test preparation course']}</td><td>{int(s['math score'])}</td><td>{int(s['reading score'])}</td><td>{int(s['writing score'])}</td><td>{round(s['average'], 1)}</td><td>{get_grade(s['average'])}</td></tr>"
    html = head + f"""
    <div class="box"><h2>Students ({len(df)})</h2>
    <form method="get"><input name="q" placeholder="Search by ID, gender or parent education" value="{q}"><button>Search</button></form>
    <table><tr><th>ID</th><th>Gender</th><th>Group</th><th>Parent Education</th><th>Prep</th><th>Math</th><th>Reading</th><th>Writing</th><th>Average</th><th>Grade</th></tr>{rows}</table>
    </div>
    """
    return render_template_string(html)


@app.route("/add", methods=["GET", "POST"])
def add():
    msg = ""
    if request.method == "POST":
        df = pd.read_csv(FILE)
        new = {
            "gender": request.form["gender"],
            "race/ethnicity": request.form["group"],
            "parental level of education": request.form["parent_education"],
            "lunch": request.form["lunch"],
            "test preparation course": request.form["prep"],
            "math score": int(request.form["math"]),
            "reading score": int(request.form["reading"]),
            "writing score": int(request.form["writing"]),
        }
        df = pd.concat([df, pd.DataFrame([new])], ignore_index=True)
        df.to_csv(FILE, index=False)
        train_model()
        msg = "<div class='result'>Student added successfully. Total students now: " + str(len(df)) + "</div>"
    html = head + f"""
    <div class="box"><h2>Add Student</h2>{msg}
    <form method="post">
    <label>Gender</label><select name="gender"><option>female</option><option>male</option></select>
    <label>Group</label><select name="group"><option>group A</option><option>group B</option><option>group C</option><option>group D</option><option>group E</option></select>
    <label>Parental Level of Education</label><select name="parent_education"><option>bachelor's degree</option><option>some college</option><option>master's degree</option><option>associate's degree</option><option>high school</option><option>some high school</option></select>
    <label>Lunch</label><select name="lunch"><option>standard</option><option>free/reduced</option></select>
    <label>Test Preparation Course</label><select name="prep"><option>none</option><option>completed</option></select>
    <label>Math Score</label><input type="number" name="math" min="0" max="100" required>
    <label>Reading Score</label><input type="number" name="reading" min="0" max="100" required>
    <label>Writing Score</label><input type="number" name="writing" min="0" max="100" required>
    <button>Add Student</button></form></div>
    """
    return render_template_string(html)


@app.route("/predict", methods=["GET", "POST"])
def predict():
    result = ""
    if request.method == "POST":
        data = pd.DataFrame([{
            "gender": request.form["gender"],
            "race/ethnicity": request.form["group"],
            "parental level of education": request.form["parent_education"],
            "lunch": request.form["lunch"],
            "test preparation course": request.form["prep"],
            "reading score": int(request.form["reading"]),
            "writing score": int(request.form["writing"]),
        }])
        math_pred = round(float(model.predict(data)[0]), 1)
        math_pred = max(0, min(100, math_pred))
        avg = round((math_pred + int(request.form["reading"]) + int(request.form["writing"])) / 3, 1)
        result = f"<div class='result'><h3>Predicted Math Score: {math_pred}</h3><p>Predicted Average: {avg} &nbsp; | &nbsp; Grade: {get_grade(avg)} &nbsp; | &nbsp; Result: {'Pass' if avg >= 40 else 'Fail'}</p></div>"
    html = head + f"""
    <div class="box"><h2>Predict Math Score (ML Model)</h2>
    <p>Model: Linear Regression | Accuracy R2 = {r2} | Average error = {mae} marks</p>{result}
    <form method="post">
    <label>Gender</label><select name="gender"><option>female</option><option>male</option></select>
    <label>Group</label><select name="group"><option>group A</option><option>group B</option><option>group C</option><option>group D</option><option>group E</option></select>
    <label>Parental Level of Education</label><select name="parent_education"><option>bachelor's degree</option><option>some college</option><option>master's degree</option><option>associate's degree</option><option>high school</option><option>some high school</option></select>
    <label>Lunch</label><select name="lunch"><option>standard</option><option>free/reduced</option></select>
    <label>Test Preparation Course</label><select name="prep"><option>none</option><option>completed</option></select>
    <label>Reading Score</label><input type="number" name="reading" min="0" max="100" required>
    <label>Writing Score</label><input type="number" name="writing" min="0" max="100" required>
    <button>Predict</button></form></div>
    """
    return render_template_string(html)


if __name__ == "__main__":
    app.run(debug=True)
