import os
import sqlite3
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

DATABASE = "guestbook.db"


def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    conn = get_db()
    entries = conn.execute(
        "SELECT name, message, created_at FROM entries ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template("index.html", entries=entries)


@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()

    conn = get_db()
    conn.execute(
        f"INSERT INTO entries (name, message) VALUES (?, ?)",
        (name, message),
    )
    conn.commit()
    conn.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)