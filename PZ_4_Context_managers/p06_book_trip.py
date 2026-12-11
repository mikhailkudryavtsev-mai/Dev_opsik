import os
import sqlite3
import tempfile
from contextlib import closing


def prepare_db(db_path):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        con.execute("DROP TABLE IF EXISTS tickets")
        con.execute("CREATE TABLE tickets (seat TEXT PRIMARY KEY, name TEXT NOT NULL)")
        con.execute("INSERT INTO tickets VALUES ('A1', 'Капитан')")
        con.commit()


def book_trip(db_path, bookings):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            for seat, name in bookings:
                con.execute("INSERT INTO tickets (seat, name) VALUES (?, ?)", (seat, name))


def read_tickets(db_path):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        return con.execute("SELECT seat, name FROM tickets ORDER BY seat").fetchall()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        db = os.path.join(folder, "ship.db")

        prepare_db(db)
        book_trip(db, [("A2", "Кот"), ("A3", "Робот")])
        assert read_tickets(db) == [("A1", "Капитан"), ("A2", "Кот"), ("A3", "Робот")]

        prepare_db(db)
        try:
            book_trip(db, [("A2", "Кот"), ("A1", "Пират")])
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError
        assert read_tickets(db) == [("A1", "Капитан")]

        prepare_db(db)
        book_trip(db, [])
        assert read_tickets(db) == [("A1", "Капитан")]

        prepare_db(db)
        try:
            book_trip(db, [("B1", "Кот"), ("B1", "Робот")])
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError
        assert read_tickets(db) == [("A1", "Капитан")]

        prepare_db(db)
        try:
            book_trip(db, [("C1", "Кот"), ("C2", None)])
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError
        assert read_tickets(db) == [("A1", "Капитан")]
