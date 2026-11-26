
from flask import Flask, render_template, request, redirect
from db import get_db_connection

app = Flask(__name__)

@app.route('/')
def home():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM expenses ORDER BY expense_date DESC")
    expenses = cursor.fetchall()

    cursor.execute("SELECT SUM(amount) AS total FROM expenses")
    total = cursor.fetchone()['total'] or 0

    cursor.execute("SELECT COUNT(*) AS count FROM expenses")
    count = cursor.fetchone()['count']

    cursor.close()
    db.close()

    return render_template(
        'index.html',
        expenses=expenses,
        total=total,
        count=count
    )

@app.route('/add', methods=['POST'])
def add():
    name = request.form['expense_name']
    category = request.form['category']
    amount = request.form['amount']
    date = request.form['expense_date']

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        """INSERT INTO expenses
        (expense_name, category, amount, expense_date)
        VALUES (%s, %s, %s, %s)""",
        (name, category, amount, date)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE expense_id = %s",
        (id,)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
