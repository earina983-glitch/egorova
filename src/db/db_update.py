import sqlite3
from db.db_con import get_connection

def update_user_info(column, info, fio):
    if column not in ('age', 'phone', 'height'):
        return
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                f"UPDATE student SET {column} = ? WHERE fio = ?",
                (info, fio)
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def update_method(new_info, name, type_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """UPDATE methods SET info_methods = ?
                WHERE name_methods = ?
                AND id_type = (SELECT id FROM data_types WHERE name = ?)""",
                (new_info, name, type_name)
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def update_marks(fio, subject, marks):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            student = c.execute(
                "SELECT id FROM student WHERE fio = ?",
                (fio,)
            ).fetchone()
            predmet = c.execute(
                "SELECT id FROM predmet WHERE name = ?",
                (subject,)
            ).fetchone()

            if student and predmet:
                c.execute(
                    "DELETE FROM ball WHERE id_student = ? AND id_predmet = ?",
                    (student['id'], predmet['id'])
                )
                for mark in marks:
                    if str(mark).isdigit():
                        c.execute(
                            "INSERT INTO ball (result, id_predmet, id_student) VALUES (?, ?, ?)",
                            (int(mark), predmet['id'], student['id'])
                        )
                con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)