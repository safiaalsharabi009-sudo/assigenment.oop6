# pip install pyodbc
import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc

# ================== نافذة التطبيق ==================
window = tk.Tk()
window.title("Students Manager")
window.geometry("600x400")

# ================== الاتصال بقاعدة البيانات ==================
def get_connection():
    server = 'DESKTOP-21PQKE8\SQLEXPRESS'
    database = 'SchoolDB'
    return pyodbc.connect(
        'DRIVER={SQL Server};'
        f'SERVER={server};'
        f'DATABASE={database};'
        'Trusted_Connection=yes;'
    )

# ================== جلب البيانات ==================
def get_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age FROM Students")
    rows = cursor.fetchall()
    conn.close()
    return rows

# ================== عرض البيانات في الجدول ==================
def show_students():
    for row in tree.get_children():
        tree.delete(row)

    for student in get_students():
        tree.insert("", tk.END, values=student)

# ================== إضافة طالب ==================
def add_student():
    name = name_entry.get()
    age = age_entry.get()

    if name == "" or age == "":
        messagebox.showwarning("تنبيه", "أدخل جميع الحقول")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Students (name, age) VALUES (?, ?)",
        (name, age)
    )
    conn.commit()
    conn.close()

    show_students()
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)

# ================== تعديل طالب ==================
def update_student():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("تنبيه", "اختر طالب للتعديل")
        return

    values = tree.item(selected, "values")
    student_id = values[0]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE Students SET name=?, age=? WHERE id=?",
        (name_entry.get(), age_entry.get(), student_id)
    )
    conn.commit()
    conn.close()

    show_students()

# ================== حذف طالب ==================
def delete_student():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("تنبيه", "اختر طالب للحذف")
        return

    values = tree.item(selected, "values")
    student_id = values[0]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()

    show_students()

# ================== تعبئة الحقول عند الاختيار ==================
def select_student(event):
    selected = tree.focus()
    values = tree.item(selected, "values")

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)

    name_entry.insert(0, values[1])
    age_entry.insert(0, values[2])

# ================== واجهة الإدخال ==================
frame = tk.Frame(window)
frame.pack(pady=10)

tk.Label(frame, text="Name").grid(row=0, column=0)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Age").grid(row=1, column=0)
age_entry = tk.Entry(frame)
age_entry.grid(row=1, column=1)

# ================== الأزرار ==================
btn_frame = tk.Frame(window)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", command=add_student, width=10).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update", command=update_student, width=10).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete", command=delete_student, width=10).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Show", command=show_students, width=10).grid(row=0, column=3, padx=5)

# ================== الجدول ==================
columns = ("ID", "Name", "Age")
tree = ttk.Treeview(window, columns=columns, show="headings")
tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")
tree.pack(fill=tk.BOTH, expand=True)

tree.bind("<<TreeviewSelect>>", select_student)

# تشغيل التطبيق
window.mainloop()
