
from flask import Flask, render_template, jsonify
import requests
import sqlite3

app = Flask(__name__)

DATABASE = "quotes.db"


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Fetch random quote and save it
@app.route("/api/quote")
def get_quote():

    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        quote = data["quote"]
        author = data["author"]

        conn = get_db_connection()

        conn.execute(
            "INSERT INTO quotes (quote, author) VALUES (?, ?)",
            (quote, author)
        )

        conn.commit()
        conn.close()

        return jsonify({
            "quote": quote,
            "author": author
        })

    except requests.RequestException:
        return jsonify({"error": "Unable to fetch quote"}), 503


# Get quote history
@app.route("/api/history")
def get_history():

    conn = get_db_connection()

    quotes = conn.execute(
        "SELECT * FROM quotes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(row) for row in quotes])

if __name__ == "__main__":
    create_table()
    app.run(debug=True, port=5003)
