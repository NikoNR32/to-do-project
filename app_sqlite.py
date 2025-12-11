from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)


def get_db():
    # kobler til lokal sqlite-fil (ingen server nødvendig)
    conn = sqlite3.connect("todo.db")
    conn.row_factory = sqlite3.Row  # gjør at vi kan bruke kolonnenavn
    return conn


def init_db():
    # lager tabellen hvis den ikke finnes
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            created_at TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
        """
    )
    conn.commit()
    conn.close()


# viser forsiden med alle oppgaver
@app.route("/")
def index():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks ORDER BY created_at DESC")
    tasks = cur.fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)


# side for å lage ny oppgave
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO tasks (title, description, created_at, completed) VALUES (?, ?, ?, ?)",
            (title, description, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), 0),
        )
        conn.commit()
        conn.close()

    

        # tilbake til forsiden etter lagring
        return redirect("/")

    return render_template("add.html")


# markerer oppgave som ferdig
@app.route("/complete/<int:task_id>")
def complete(task_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect("/")
@app.route("/Nikolai>")
def Nikolai():
    return "Hei, Nikolai!"


# sletter en oppgave
@app.route("/delete/<int:task_id>")
def delete(task_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect("/")


if __name__ == "__main__":
    # sørger for at databasen/tabellen finnes
    init_db()
    app.run(debug=True)
