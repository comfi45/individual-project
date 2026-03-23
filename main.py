import tkinter as tk
from tkinter import messagebox
import json

#note - записка

# Функция для добавления новой заметки
def add_note():
    note = text_entry.get("1.0", tk.END).strip() # забирает весь текст из поля ввода (от первой строки до конца) и убирает лишние пробелы/пустые строки по краям.
    if not note: # если поле пустое, прерывает работу функции, чтобы не сохранять «пустоту.
        return

    # Загружаем существующие заметки
    try:
        with open('notes.json', 'r') as file: # пытается открыть файл notes.json. Если его нет (первый запуск), создает пустой список notes = [].
            notes = json.load(file)
    except FileNotFoundError:
        notes = []

    # Добавляем новую заметку
    notes.append(note)

    # Сохраняем заметки обратно в файл
    with open('notes.json', 'w') as file: # перезаписывает файл, сохраняя обновленный список в формате JSON.
        json.dump(notes, file)

    # очищает поле ввода.
    clear_text()
    # обновляет список на экране.
    show_notes()


# Функция для отображения списка заметок
def show_notes():
    listbox.delete(0, tk.END) # полностью очищает визуальный список в окне перед обновлением.
    try:
        with open('notes.json', 'r') as file:
            notes = json.load(file)
            for idx, note in enumerate(notes): # перебирает все заметки из файла.
                listbox.insert(tk.END, f"{idx + 1}. {note[:30]}.") # добавляет заметку в список интерфейса, нумерует её и обрезает текст до 30 символов для компактности.

    except FileNotFoundError:
        pass


# Функция для удаления выбранной заметки
def delete_note():
    selected = listbox.curselection() # получает индекс (порядковый номер) строки, которую выделил пользователь.
    if not selected:
        return

    index = int(selected[0]) # берет первый элемент из корзины выделения (если выбрано несколько, удалится первая).

    try:
        with open('notes.json', 'r') as file:
            notes = json.load(file)

        del notes[index] #  удаляет заметку из списка по этому индексу.

        with open('notes.json', 'w') as file:
            json.dump(notes, file)
        # файл перезаписывается и интерфейс обновляется.
        show_notes()
    except Exception as e:
        print(e)


# Очистка поля ввода
def clear_text(): # просто удаляет всё из текстового поля text_entry.
    text_entry.delete("1.0", tk.END)


# Основной интерфейс
root = tk.Tk()
root.title("Приложение заметок")

# frame, label, text_entry, add_button — создание
# и размещение элементов управления (надписи, поля ввода и кнопки «Добавить»).

# Верхняя часть: Ввод текста
frame = tk.Frame(root)
frame.pack(pady=10)
# Средняя часть: Список с прокруткой
label = tk.Label(frame, text="Новая заметка:")
label.grid(row=0, column=0, sticky='w')

text_entry = tk.Text(frame, height=5, width=50)
text_entry.grid(row=1, column=0, pady=(0, 10))

add_button = tk.Button(frame, text="Добавить заметку", command=add_note)
add_button.grid(row=2, column=0, sticky='ew')

# listbox и scrollbar — создание списка заметок и полосы прокрутки для него.

listbox_frame = tk.Frame(root)
listbox_frame.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(listbox_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(listbox_frame, yscrollcommand=scrollbar.set)
listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.config(command=listbox.yview)

# Нижняя часть: Кнопка удаления
delete_button = tk.Button(root, text="Удалить выбранную заметку", command=delete_note)
delete_button.pack(pady=10)

show_notes()  # Отобразить имеющиеся заметки сразу при запуске

#root.mainloop() — бесконечный цикл,
# который держит окно открытым и
# ловит нажатия кнопок.
root.mainloop()
