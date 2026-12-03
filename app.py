
from flask import Flask, render_template, request, redirect
import sqlite3
from database import create_database
create_database()

app = Flask(__name__)

DATABASE = "database/employees.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    return connection


@app.route("/")
def home():
    connection = get_db_connection()

    employees = connection.execute(
        "SELECT * FROM employees"
    ).fetchall()

    connection.close()

    return render_template("index.html", employees=employees)


@app.route("/add", methods=["POST"])
def add_employee():
    name = request.form["name"]
    email = request.form["email"]
    department = request.form["department"]

    connection = get_db_connection()

    connection.execute(
        "INSERT INTO employees (name, email, department) VALUES (?, ?, ?)",
        (name, email, department)
    )

    connection.commit()
    connection.close()

    return redirect("/")


@app.route("/delete/<int:employee_id>", methods=["POST"])
def delete_employee(employee_id):
    connection = get_db_connection()

    connection.execute(
        "DELETE FROM employees WHERE id = ?",
        (employee_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

