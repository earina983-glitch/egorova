from tkinter import *
from tkinter import messagebox
from pathlib import Path
from db.db_select import login_select
from prakt10 import startwin

img_path = Path(__file__).parent / "img"

root = Tk()
root.title("Егорова")
root.geometry('400x280')
root['bg'] = '#2B3E50'
root.resizable(False, False)


def close_root():
    root.destroy()


def login_action():
    login_val = entry_login.get()
    psw_val = entry_psw.get()
    user = login_select(login_val)
    if user and user['psw'] == psw_val and user['role'] in ('admin', 'user'):
        root.destroy()
        startwin(login_val, user['role']).mainloop()
    else:
        res = messagebox.askretrycancel("Ошибка", 'Неверный логин или пароль.', detail='Повторить попытку?')
        if res:
            entry_login.delete(0, END)
            entry_psw.delete(0, END)


label_title = Label(root, text='🔐 Авторизация', fg='white', bg='#2B3E50', font=('Arial', 16, 'bold'))
label_title.pack(pady=10)

frame_login = Frame(root, bg="#2B3E50")
frame_login.pack(pady=20)
img_login = PhotoImage(file=img_path / "login.png")
lbl_img_login = Label(frame_login, image=img_login, bg="#2B3E50")
lbl_img_login.pack(side="left", padx=20)
entry_login = Entry(frame_login, font=("Arial", 12), width=25, bd=0)
entry_login.pack(ipady=5)

frame_psw = Frame(root, bg="#2B3E50")
frame_psw.pack(pady=20)
img_psw = PhotoImage(file=img_path / "psw.png")
lbl_img_psw = Label(frame_psw, image=img_psw, bg="#2B3E50")
lbl_img_psw.pack(side="left", padx=20)
entry_psw = Entry(frame_psw, font=("Arial", 12), width=25, bd=0, show="*")
entry_psw.pack(side="left", ipady=4)

frame_buttons = Frame(root, bg="#2B3E50")
frame_buttons.pack(pady=25)
btn_cancel = Button(frame_buttons, text="Отмена", font=("Arial", 12), bg="#7F8C8D", fg="white", width=15, command=close_root)
btn_cancel.pack(side="left", padx=10)
btn_login = Button(frame_buttons, text="Войти", font=("Arial", 12), bg="#E74C3C", fg="white", width=15, command=login_action)
btn_login.pack(side="left", padx=10)

root.mainloop()
