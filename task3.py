from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("coffee.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS coffee(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        votes INTEGER DEFAULT 0
    )
    """)

    count = conn.execute("SELECT COUNT(*) FROM coffee").fetchone()[0]

    if count == 0:
        coffees = [
            ("Espresso",0),
            ("Cappuccino",0),
            ("Latte",0),
            ("Mocha",0)
        ]

        conn.executemany(
            "INSERT INTO coffee(name,votes) VALUES(?,?)",
            coffees
        )

    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/coffee")
def coffee():
    conn = get_db()
    data = conn.execute("SELECT * FROM coffee").fetchall()
    conn.close()

    return jsonify([dict(i) for i in data])

@app.route("/vote/<int:id>", methods=["POST"])
def vote(id):
    conn = get_db()

    conn.execute(
        "UPDATE coffee SET votes=votes+1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message":"Vote Added"})

if __name__=="__main__":
    init_db()
    app.run(debug=True)