import sqlite3
from db.db_con import get_connection

def users_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT * FROM student
            """)
            res = res.fetchall()
        if not res:
            print("No data")
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in users_select_all", error)
        return


def login_select(login):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT * FROM login_psw WHERE login = ?
            """, (login,))
            res = res.fetchone()
        if not res:
            print("No data")
            return None
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in login_select", error)
        return None


def user_info_select(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT * FROM student WHERE fio = ?
            """, (fio,))
            res = res.fetchone()
        if not res:
            print("No data")
            return None
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in user_info_select", error)
        return None


def users_select_all_ball(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT predmet.name, ball.result FROM student
                JOIN ball ON student.id = ball.id_student
                JOIN predmet ON ball.id_predmet = predmet.id
                WHERE student.fio = ?
            """, (fio,))
            res = res.fetchall()
        if not res:
            print("No data")
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in users_select_all_ball", error)
        return


def predmet_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT * FROM predmet
            """)
            res = res.fetchall()
        if not res:
            print("No data")
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in predmet_select_all", error)
        return


def type_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT * FROM data_types
            """)
            res = res.fetchall()
        if not res:
            print("No data")
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in type_select_all", error)
        return


def name_method_select(type_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT * FROM methods
                WHERE id_type = (
                    SELECT id FROM data_types WHERE name = ?
                )
            """, (type_name,))
            res = res.fetchall()
        if not res:
            print("No data")
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in name_method_select", error)
        return


def info_method_select(method_name, type_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
                SELECT methods.*
                FROM methods
                JOIN data_types ON methods.id_type = data_types.id
                WHERE methods.name_methods = ? AND data_types.name = ?
            """, (method_name, type_name))
            res = res.fetchone()
        if not res:
            print("No data")
            return None
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in info_method_select", error)
        return None


if __name__ == "__main__":
    pass

