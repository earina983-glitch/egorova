from tkinter import *
from tkinter import ttk, filedialog, messagebox
from db.db_select import users_select_all, user_info_select, users_select_all_ball, predmet_select_all, type_select_all, name_method_select, info_method_select
from db.db_update import update_user_info, update_method, update_marks
from db.db_insert import predmet_insert


def startwin(user, role):
    main_root = Tk()
    main_root.title("Егорова")
    main_root.geometry("600x450")
    main_root['bg'] = '#CFCFCF'

    def exit_app():
        main_root.destroy()

    def o_prog():
        messagebox.showinfo("О программе", "Разработано для просмотра оценок и методов Python")

    def rukovodstvo():
        messagebox.showinfo("Руководство пользователя", "Выберите ученика и раздел, чтобы посмотреть информацию. Кнопка «Обновить» сохраняет изменения.")

    def open_file_dialog():
        try:
            text_frame = text1 if notebook.index("current") == 0 else text2
            filepath = filedialog.askopenfilename()
            if filepath != "":
                with open(filepath, "r", encoding="utf-8") as file:
                    text = file.read()
                text_frame.delete("1.0", END)
                text_frame.insert("1.0", text)
        except:
            return

    def save_file_dialog():
        try:
            text_frame = text1 if notebook.index("current") == 0 else text2
            filepath = filedialog.asksaveasfilename()
            if filepath != "":
                with open(filepath, "w", encoding="utf-8") as file:
                    file.write(text_frame.get("1.0", END))
        except:
            return

    main_root.option_add("*tearOff", FALSE)
    main_menu = Menu(main_root)
    file_menu = Menu(main_menu)
    file_menu.add_command(label="Открыть", command=open_file_dialog)
    file_menu.add_command(label="Сохранить", command=save_file_dialog)
    file_menu.add_command(label="Выход", command=exit_app)
    help_menu = Menu(main_menu)
    help_menu.add_command(label="О программе", command=o_prog)
    help_menu.add_command(label="Руководство пользователя", command=rukovodstvo)
    main_menu.add_cascade(label="Файл", menu=file_menu)
    main_menu.add_cascade(label="Справка", menu=help_menu)
    main_root.config(menu=main_menu)

    notebook = ttk.Notebook(main_root)
    notebook.pack(expand=True, fill=BOTH, padx=5, pady=5)

    frame1 = Frame(notebook, bg='#CFCFCF')
    frame1.pack(fill=BOTH, expand=TRUE)
    notebook.add(frame1, text="Оценки")

    def selected_student(event):
        name = students.get()
        selection['values'] = ["возраст", "телефон", "рост", "оценки"]
        selection.set('')
        text1.delete("1.0", END)

    def selected_selection(event):
        name = students.get()
        field = selection.get()
        if name and field:
            text1.delete("1.0", END)
            if field == "оценки":
                marks = users_select_all_ball(name)
                result = {}
                for item in marks:
                    result.setdefault(item['name'], []).append(str(item['result']))
                text1.insert("1.0", "\n".join(f"{key}: {' '.join(value)}" for key, value in result.items()))
            else:
                info = user_info_select(name)
                field_names = {"возраст": "age", "телефон": "phone", "рост": "height"}
                text1.insert("1.0", str(info[field_names[field]]))

    students = ttk.Combobox(frame1, values=[i['fio'] for i in users_select_all()], state="readonly", width=30)
    students.pack(pady=10)
    students.bind("<<ComboboxSelected>>", selected_student)
    selection = ttk.Combobox(frame1, state="readonly", width=30)
    selection.pack(pady=10)
    selection.bind("<<ComboboxSelected>>", selected_selection)
    text1 = Text(frame1, width=50, height=10, bg='white')
    text1.pack(pady=5, padx=10, fill=BOTH, expand=True)

    frame2 = Frame(notebook, bg='#CFCFCF')
    frame2.pack(fill=BOTH, expand=TRUE)
    notebook.add(frame2, text="Методы")

    def selected_type(event):
        dtype = types_combo.get()
        methods_combo['values'] = [i['name_methods'] for i in name_method_select(dtype)]
        methods_combo.set('')
        text2.delete("1.0", END)

    def selected_method(event):
        dtype = types_combo.get()
        method_name = methods_combo.get()
        if dtype and method_name:
            info = info_method_select(method_name, dtype)
            text2.delete("1.0", END)
            if info:
                text2.insert("1.0", info['info_methods'])

    types_combo = ttk.Combobox(frame2, values=[i['name'] for i in type_select_all()], state="readonly", width=30)
    types_combo.pack(pady=10)
    types_combo.bind("<<ComboboxSelected>>", selected_type)
    methods_combo = ttk.Combobox(frame2, state="readonly", width=30)
    methods_combo.pack(pady=10)
    methods_combo.bind("<<ComboboxSelected>>", selected_method)
    text2 = Text(frame2, width=50, height=10, bg='white')
    text2.pack(pady=5, padx=10, fill=BOTH, expand=True)

    def update():
        if role != 'admin':
            messagebox.showinfo("Обновление", "Изменять данные может только администратор")
            return
        name = students.get()
        field = selection.get()
        value = text1.get("1.0", END).strip()
        if not name or not field or not value:
            return
        if field == "оценки":
            result = {}
            for line in value.splitlines():
                if not line.strip():
                    continue
                subject, sep, marks_text = line.partition(':')
                subject = subject.strip()
                marks = marks_text.replace(',', ' ').split()
                if not sep or not subject or subject in result or any(i not in ('1', '2', '3', '4', '5') for i in marks):
                    messagebox.showwarning("Оценки", "Проверьте строку " + line)
                    return
                result[subject] = marks

            subjects = [i['name'] for i in predmet_select_all()]
            for item in users_select_all_ball(name):
                result.setdefault(item['name'], [])
            for subject, marks in result.items():
                if subject not in subjects:
                    predmet_insert(subject)
                update_marks(name, subject, marks)
            selected_selection(None)
        else:
            field_names = {"возраст": "age", "телефон": "phone", "рост": "height"}
            update_user_info(field_names[field], value, name)
        messagebox.showinfo("Обновление", "Данные обновлены")

    def upd_method():
        if role != 'admin':
            messagebox.showinfo("Обновление", "Изменять данные может только администратор")
            return
        dtype = types_combo.get()
        method_name = methods_combo.get()
        if dtype and method_name:
            update_method(text2.get("1.0", END).strip(), method_name, dtype)
            messagebox.showinfo("Обновление", "Данные обновлены")

    button_update = Button(frame1, text="Обновить", bg='red', fg='white', width=40, command=update)
    button_update.pack(pady=10)

    button_method = Button(frame2, text="Обновить", bg='red', fg='white', width=40, command=upd_method)
    button_method.pack(pady=10)

    return main_root

if __name__ == "__main__":
    startwin("","admin").mainloop()
