from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            due_date TEXT,
            status TEXT
        )
    ''')

    conn.commit()
    conn.close()

def get_tasks():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()
    return tasks

@app.route("/")
def home():
    tasks = get_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")
    due_date = request.form.get("due_date")
    status = request.form.get("status")

    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, due_date, status) VALUES (?, ?, ?)",
        (title, due_date, status)
    )

    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/delete/<int:id>")
def delete_task(id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_task(id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    if request.method == "POST":
        title = request.form.get("title")
        due_date = request.form.get("due_date")
        status = request.form.get("status")

        cursor.execute(
            "UPDATE tasks SET title=?, due_date=?, status=? WHERE id=?",
            (title, due_date, status, id)
        )

        conn.commit()
        conn.close()
        return redirect("/")

    cursor.execute("SELECT * FROM tasks WHERE id=?", (id,))
    task = cursor.fetchone()
    conn.close()

    return render_template("edit.html", task=task)

init_db()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)