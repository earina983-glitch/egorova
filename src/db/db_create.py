import sqlite3
from db_con import get_connection


def users():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS student (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fio TEXT NOT NULL UNIQUE,
                    age TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    height TEXT NOT NULL
                )
            """)
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def predmets():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS predmet (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE
                )
            """)
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def balls():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS ball (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    result INTEGER NOT NULL,
                    id_predmet INTEGER NOT NULL,
                    id_student INTEGER NOT NULL,
                    FOREIGN KEY (id_predmet) REFERENCES predmet (id),
                    FOREIGN KEY (id_student) REFERENCES student (id)
                )
            """)
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def login():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS login_psw (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    login TEXT NOT NULL UNIQUE,
                    psw TEXT NOT NULL,
                    role TEXT NOT NULL,
                    id_student INTEGER,
                    FOREIGN KEY (id_student) REFERENCES student (id)
                )
            """)
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def types():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS data_types (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE
                )
            """)
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def methods():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS methods (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name_methods TEXT NOT NULL,
                    info_methods TEXT NOT NULL,
                    id_type INTEGER NOT NULL,
                    FOREIGN KEY (id_type) REFERENCES data_types (id)
                )
            """)
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


if __name__ == "__main__":
    pass
    # users()
    # predmets()
    # balls()
    # login()
    # types()
    # methods()
