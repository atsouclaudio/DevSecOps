import os
import sqlite3


def get_password():
    # ✅ le secret vient de l'environnement (ou d'un coffre-fort), jamais du dépôt
    return os.environ["DB_PASSWORD"]


def get_conn(path=":memory:"):
    return sqlite3.connect(path)


def find_student(conn, name):
    # ✅ requête paramétrée : la valeur n'est jamais interprétée comme du SQL
    return conn.execute(
        "SELECT id, name, email FROM students WHERE name = ?", (name,)
    ).fetchall()
