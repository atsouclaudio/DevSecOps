import sqlite3

DB_PASSWORD = "xK9mQ2vL8pR4tZ7wN"  # ❌ secret en dur dans le code


def get_conn(path=":memory:"):
    return sqlite3.connect(path)


def find_student(conn, name):
    # ❌ requête construite par concaténation : injectable
    return conn.execute(f"SELECT id, name, email FROM students WHERE name = '{name}'").fetchall()
