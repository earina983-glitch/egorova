import sqlite3

from db.db_con import get_connection

def user_insert(fio, age, phone, height):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                "INSERT OR IGNORE INTO student (fio, age, phone, height) VALUES (?, ?, ?, ?)",
                (fio, age, phone, height)
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def login_insert(login, psw, role, fio=None):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT OR IGNORE INTO login_psw (login, psw, role, id_student)
                VALUES (?, ?, ?, (SELECT id FROM student WHERE fio = ?))""",
                (login, psw, role, fio)
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def predmet_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("INSERT OR IGNORE INTO predmet (name) VALUES (?)", (name,))
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def ball_insert(result, predmet_name, fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO ball (result, id_predmet, id_student) VALUES (?,
                (SELECT id FROM predmet WHERE name = ?),
                (SELECT id FROM student WHERE fio = ?))""",
                (result, predmet_name, fio)
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def type_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("INSERT OR IGNORE INTO data_types (name) VALUES (?)", (name,))
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def method_insert(name, info, type_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO methods (name_methods, info_methods, id_type)
                SELECT ?, ?, id FROM data_types WHERE name = ?
                AND NOT EXISTS (SELECT 1 FROM methods WHERE name_methods = ? AND id_type =
                (SELECT id FROM data_types WHERE name = ?))""",
                (name, info, type_name, name, type_name)
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


if __name__ == "__main__":
    from evaluations import dict_group
    from method_type import data_types

    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("SELECT COUNT(*) FROM student")
            has_students = c.fetchone()[0]

        if has_students == 0:
            for fio, student_info in dict_group.items():
                user_insert(
                    fio,
                    student_info['возраст'],
                    student_info['телефон'],
                    student_info['рост']
                )
                login_insert(fio, student_info['телефон'], 'user', fio)

                for subject, marks in student_info['оценки'].items():
                    predmet_insert(subject)

                    for mark in marks:
                        ball_insert(mark, subject, fio)

        login_insert('admin', 'admin', 'admin')
        login_insert('user', 'user', 'user')

        for type_name, methods_info in data_types.items():
            type_insert(type_name)

            for method_name, info in methods_info.items():
                method_insert(method_name, info, type_name)

    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)
