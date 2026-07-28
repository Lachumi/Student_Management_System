from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database and table
conn = sqlite3.connect("student.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll TEXT
)
""")
conn.close()

@app.route("/")
def index():
    conn = sqlite3.connect("student.db")
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    roll = request.form["roll"]

    conn = sqlite3.connect("student.db")
    conn.execute("INSERT INTO students(name, roll) VALUES(?, ?)", (name, roll))
    conn.commit()
    conn.close()

    return redirect("/")
@app.route("/")
def home():

    search = request.args.get("search")

    conn = sqlite3.connect("student.db")

    if search:
        students = conn.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            ('%' + search + '%',)
        ).fetchall()

    else:
        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        students=students
    )

@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("student.db")
    conn.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)