
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "students.db"


# Connect to database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create student table
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Homepage - Display students
@app.route("/")
def home():
    conn = get_db()
    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return render_template("index.html", students=students)


# Add student
@app.route("/add", methods=["POST"])
def add_student():

    name = request.form["name"].strip()
    email = request.form["email"].strip()
    course = request.form["course"].strip()

    if name and email and course:
        conn = get_db()

        conn.execute(
            "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
            (name, email, course)
        )

        conn.commit()
        conn.close()

    return redirect(url_for("home"))


# Edit student
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    conn = get_db()

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip()
        course = request.form["course"].strip()

        if name and email and course:
            conn.execute(
                "UPDATE students SET name=?, email=?, course=? WHERE id=?",
                (name, email, course, id)
            )

            conn.commit()
            conn.close()

            return redirect(url_for("home"))

    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    if student is None:
        return "Student not found", 404

    return render_template("edit.html", student=student)


# Delete student
@app.route("/delete/<int:id>", methods=["POST"])
def delete_student(id):

    conn = get_db()

    conn.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
