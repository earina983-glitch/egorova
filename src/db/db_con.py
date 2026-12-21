import sqlite3
from pathlib import Path

db_path = Path(__file__).with_name("app.db")


def get_connection():
    try:
        con = sqlite3.connect(db_path)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        print("Успешное подключение!")
        return con
    except Exception:
        print("Ошибка подключения!")
