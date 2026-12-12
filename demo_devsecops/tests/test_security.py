import pytest
from app.db import get_conn, find_student


@pytest.fixture
def conn():
    c = get_conn()
    c.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    c.executemany("INSERT INTO students (name, email) VALUES (?, ?)",
                  [("Ama", "ama@univ.tg"), ("Kofi", "kofi@univ.tg")])
    return c


def test_recherche_normale(conn):
    assert len(find_student(conn, "Ama")) == 1


def test_injection_ne_renvoie_rien(conn):
    # Un payload classique ne doit JAMAIS renvoyer toute la table
    assert find_student(conn, "' OR '1'='1") == []
