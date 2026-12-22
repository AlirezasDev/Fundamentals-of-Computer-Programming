import os
import sqlite3
from flask import Flask, g, redirect, render_template, request, url_for

app = Flask(__name__)
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config.get("DATABASE", DATABASE))
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publisher TEXT NOT NULL,
            price INTEGER NOT NULL
        )
        """
    )
    db.commit()


@app.route("/", methods=["GET"])
def index():
    init_db()
    query = request.args.get("q", "").strip()
    db = get_db()
    if query:
        like = f"%{query}%"
        books = db.execute(
            """
            SELECT id, title, author, publisher, price
            FROM books
            WHERE title LIKE ? OR author LIKE ? OR publisher LIKE ?
            ORDER BY id DESC
            """,
            (like, like, like),
        ).fetchall()
    else:
        books = db.execute(
            "SELECT id, title, author, publisher, price FROM books ORDER BY id DESC"
        ).fetchall()
    return render_template("index.html", books=books, query=query)


@app.route("/add", methods=["POST"])
def add_book():
    init_db()
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    publisher = request.form.get("publisher", "").strip()
    price_raw = request.form.get("price", "0").strip()

    if title and author and publisher:
        try:
            price = max(0, int(price_raw))
        except ValueError:
            price = 0
        db = get_db()
        db.execute(
            "INSERT INTO books (title, author, publisher, price) VALUES (?, ?, ?, ?)",
            (title, author, publisher, price),
        )
        db.commit()
    return redirect(url_for("index"))


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete_book(book_id):
    init_db()
    db = get_db()
    db.execute("DELETE FROM books WHERE id = ?", (book_id,))
    db.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
