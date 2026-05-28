# -----------------------------------------------
# Reminder App in Python + Tkinter + MySQL
# -----------------------------------------------

import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import mysql.connector
from datetime import datetime

# -------------------- Database Connection --------------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",          # <-- Change this
    "password": "RAHUL123",  # <-- Change this
    "database": "reminder_app"
}

conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor()

# -------------------- Main Window --------------------
root = tk.Tk()
root.title("Reminder App")
root.geometry("900x600")
root.configure(bg="#f0f8ff")

style = ttk.Style()
style.theme_use('clam')

# ---------- Frames ----------
top_frame = tk.Frame(root, bg="#4682b4", height=80)
top_frame.pack(side="top", fill="x")

main_frame = tk.Frame(root, bg="#f0f8ff")
main_frame.pack(fill="both", expand=True)

# ---------- Top Frame ----------
title = tk.Label(top_frame, text="⏰ Reminder App", font=("Helvetica", 24, "bold"), bg="#4682b4", fg="white")
title.pack(pady=20)

# -------------------- Global Variables --------------------
current_user_id = None

# -------------------- Login Frame --------------------
def login_frame():
    for widget in main_frame.winfo_children():
        widget.destroy()

    lbl = tk.Label(main_frame, text="Login", font=("Helvetica", 18, "bold"), bg="#f0f8ff")
    lbl.pack(pady=20)

    form_frame = tk.Frame(main_frame, bg="#f0f8ff")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="Username:", bg="#f0f8ff").grid(row=0, column=0, padx=5, pady=5)
    tk.Label(form_frame, text="Password:", bg="#f0f8ff").grid(row=1, column=0, padx=5, pady=5)

    username_var = tk.StringVar()
    password_var = tk.StringVar()

    username_entry = tk.Entry(form_frame, textvariable=username_var)
    password_entry = tk.Entry(form_frame, textvariable=password_var, show="*")

    username_entry.grid(row=0, column=1, padx=5, pady=5)
    password_entry.grid(row=1, column=1, padx=5, pady=5)

    def login():
        global current_user_id
        username = username_var.get()
        password = password_var.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "Enter all fields")
            return

        cursor.execute("SELECT user_id FROM users WHERE username=%s AND password=%s", (username, password))
        result = cursor.fetchone()
        if result:
            current_user_id = result[0]
            main_menu()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    tk.Button(main_frame, text="Login", bg="#4682b4", fg="white", command=login).pack(pady=10)
    tk.Button(main_frame, text="Register", bg="#32cd32", fg="white", command=register_frame).pack(pady=5)

# -------------------- Register Frame --------------------
def register_frame():
    for widget in main_frame.winfo_children():
        widget.destroy()

    lbl = tk.Label(main_frame, text="Register", font=("Helvetica", 18, "bold"), bg="#f0f8ff")
    lbl.pack(pady=20)

    form_frame = tk.Frame(main_frame, bg="#f0f8ff")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="Username:", bg="#f0f8ff").grid(row=0, column=0, padx=5, pady=5)
    tk.Label(form_frame, text="Password:", bg="#f0f8ff").grid(row=1, column=0, padx=5, pady=5)

    username_var = tk.StringVar()
    password_var = tk.StringVar()

    username_entry = tk.Entry(form_frame, textvariable=username_var)
    password_entry = tk.Entry(form_frame, textvariable=password_var, show="*")

    username_entry.grid(row=0, column=1, padx=5, pady=5)
    password_entry.grid(row=1, column=1, padx=5, pady=5)

    def register():
        username = username_var.get()
        password = password_var.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "Enter all fields")
            return

        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        if cursor.fetchone():
            messagebox.showerror("Error", "Username already exists")
            return

        cursor.execute("INSERT INTO users (username, password) VALUES (%s,%s)", (username, password))
        conn.commit()
        messagebox.showinfo("Success", "Registered successfully!")
        login_frame()

    tk.Button(main_frame, text="Register", bg="#32cd32", fg="white", command=register).pack(pady=10)
    tk.Button(main_frame, text="Back to Login", bg="#4682b4", fg="white", command=login_frame).pack(pady=5)

# -------------------- Main Menu --------------------
def main_menu():
    for widget in main_frame.winfo_children():
        widget.destroy()

    lbl = tk.Label(main_frame, text="Your Reminders", font=("Helvetica", 18, "bold"), bg="#f0f8ff")
    lbl.pack(pady=20)

    # Treeview
    columns = ("ID", "Title", "Description", "Date", "Time", "Status")
    tree = ttk.Treeview(main_frame, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
    tree.pack(fill="both", expand=True, padx=20, pady=10)

    # Load reminders
    def load_reminders():
        for i in tree.get_children():
            tree.delete(i)
        cursor.execute("SELECT reminder_id, title, description, reminder_date, reminder_time, status FROM reminders WHERE user_id=%s", (current_user_id,))
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    load_reminders()

    # Form to add reminder
    form_frame = tk.Frame(main_frame, bg="#f0f8ff")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="Title:", bg="#f0f8ff").grid(row=0, column=0, padx=5, pady=5)
    tk.Label(form_frame, text="Description:", bg="#f0f8ff").grid(row=1, column=0, padx=5, pady=5)
    tk.Label(form_frame, text="Date:", bg="#f0f8ff").grid(row=2, column=0, padx=5, pady=5)
    tk.Label(form_frame, text="Time:", bg="#f0f8ff").grid(row=3, column=0, padx=5, pady=5)

    title_var = tk.StringVar()
    desc_var = tk.StringVar()
    date_var = tk.StringVar()
    time_var = tk.StringVar()

    title_entry = tk.Entry(form_frame, textvariable=title_var)
    desc_entry = tk.Entry(form_frame, textvariable=desc_var)
    date_entry = DateEntry(form_frame, textvariable=date_var, date_pattern="yyyy-mm-dd")
    time_entry = tk.Entry(form_frame, textvariable=time_var)

    title_entry.grid(row=0, column=1, padx=5, pady=5)
    desc_entry.grid(row=1, column=1, padx=5, pady=5)
    date_entry.grid(row=2, column=1, padx=5, pady=5)
    time_entry.grid(row=3, column=1, padx=5, pady=5)

    # Buttons
    def add_reminder():
        title = title_var.get()
        desc = desc_var.get()
        date = date_var.get()
        time = time_var.get()

        if title == "" or date == "" or time == "":
            messagebox.showerror("Error", "Fill required fields!")
            return

        cursor.execute("INSERT INTO reminders (user_id, title, description, reminder_date, reminder_time) VALUES (%s,%s,%s,%s,%s)",
                       (current_user_id, title, desc, date, time))
        conn.commit()
        messagebox.showinfo("Success", "Reminder added successfully!")
        load_reminders()

    def delete_reminder():
        selected = tree.focus()
        if not selected:
            messagebox.showerror("Error", "Select a reminder to delete")
            return
        values = tree.item(selected, "values")
        reminder_id = values[0]
        cursor.execute("DELETE FROM reminders WHERE reminder_id=%s", (reminder_id,))
        conn.commit()
        messagebox.showinfo("Deleted", "Reminder deleted successfully!")
        load_reminders()

    def mark_completed():
        selected = tree.focus()
        if not selected:
            messagebox.showerror("Error", "Select a reminder to mark as completed")
            return
        values = tree.item(selected, "values")
        reminder_id = values[0]
        cursor.execute("UPDATE reminders SET status='Completed' WHERE reminder_id=%s", (reminder_id,))
        conn.commit()
        load_reminders()

    btn_frame = tk.Frame(main_frame, bg="#f0f8ff")
    btn_frame.pack(pady=10)

    tk.Button(btn_frame, text="Add Reminder", bg="#4682b4", fg="white", command=add_reminder).grid(row=0, column=0, padx=5)
    tk.Button(btn_frame, text="Delete Reminder", bg="#dc143c", fg="white", command=delete_reminder).grid(row=0, column=1, padx=5)
    tk.Button(btn_frame, text="Mark Completed", bg="#32cd32", fg="white", command=mark_completed).grid(row=0, column=2, padx=5)
    tk.Button(btn_frame, text="Logout", bg="#ffa500", fg="white", command=login_frame).grid(row=0, column=3, padx=5)

# -------------------- Start App --------------------
login_frame()
root.mainloop()
