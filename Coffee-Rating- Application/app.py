from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('coffee.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coffee (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            votes INTEGER
        )
    ''')

    coffees = [
        ('Cappuccino', 0),
        ('Espresso', 0),
        ('Latte', 0)
    ]

    cursor.execute("SELECT COUNT(*) FROM coffee")

    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO coffee (name, votes) VALUES (?, ?)",
            coffees
        )

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():

    conn = sqlite3.connect('coffee.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM coffee")

    coffees = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        coffees=coffees
    )

@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):

    conn = sqlite3.connect('coffee.db')
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id=?",
        (coffee_id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)