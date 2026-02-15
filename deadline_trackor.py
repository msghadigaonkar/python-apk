import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import openpyxl
from tkcalendar import DateEntry   # ✅ calendar added

# ---------- Functions ----------

def calculate_days_left(deadline):
    try:
        today = datetime.today()
        due = datetime.strptime(deadline, "%Y-%m-%d")
        days = (due - today).days
        return f"{days} days"
    except:
        return "Invalid"

def add_assignment():
    name = name_entry.get()
    subject = subject_entry.get()
    deadline = deadline_entry.get()  # gets date from calendar
    status = status_var.get()
    priority = priority_var.get()

    if name == "" or subject == "" or deadline == "":
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    days_left = calculate_days_left(deadline)

    tree.insert("", "end", values=(
        name, subject, deadline, status, priority, days_left
    ))

    # Clear fields
    name_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)

def delete_assignment():
    selected = tree.selection()
    if selected:
        tree.delete(selected)
    else:
        messagebox.showwarning("Warning", "Select a row to delete!")

def export_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Assignments"

    headers = ["Name", "Subject", "Deadline", "Status", "Priority", "Days Left"]
    ws.append(headers)

    for row in tree.get_children():
        ws.append(tree.item(row)["values"])

    wb.save("assignments.xlsx")
    messagebox.showinfo("Success", "Data exported to assignments.xlsx")

def reset_fields():
    name_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)
    deadline_entry.set_date(datetime.today())
    status_var.set("Pending")
    priority_var.set("Medium")

# ---------- Main Window ----------

root = tk.Tk()
root.title("Smart Assignment Deadline Tracker")
root.geometry("1000x650")
root.configure(bg="#0f172a")

# ---------- Title ----------

title = tk.Label(
    root,
    text="Smart Assignment Deadline Tracker",
    font=("Segoe UI", 26, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
title.pack(pady=20)

# ---------- Input Frame ----------

input_frame = tk.Frame(root, bg="#0f172a")
input_frame.pack(pady=10)

label_style = {"font": ("Segoe UI", 13), "bg": "#0f172a", "fg": "white"}
entry_style = {"font": ("Segoe UI", 13), "width": 22}

tk.Label(input_frame, text="Assignment:", **label_style).grid(row=0, column=0, padx=15, pady=10, sticky="e")
name_entry = tk.Entry(input_frame, **entry_style)
name_entry.grid(row=0, column=1, padx=15, pady=10)

tk.Label(input_frame, text="Subject:", **label_style).grid(row=1, column=0, padx=15, pady=10, sticky="e")
subject_entry = tk.Entry(input_frame, **entry_style)
subject_entry.grid(row=1, column=1, padx=15, pady=10)

# ✅ Calendar Date Picker Added
tk.Label(input_frame, text="Deadline:", **label_style).grid(row=2, column=0, padx=15, pady=10, sticky="e")
deadline_entry = DateEntry(
    input_frame,
    width=20,
    font=("Segoe UI", 13),
    date_pattern="yyyy-mm-dd",  # same format as before
    background="#3b82f6",
    foreground="white",
    borderwidth=2
)
deadline_entry.grid(row=2, column=1, padx=15, pady=10)

# Dropdowns
status_var = tk.StringVar(value="Pending")
priority_var = tk.StringVar(value="Medium")

tk.Label(input_frame, text="Status:", **label_style).grid(row=0, column=2, padx=15, pady=10)
status_menu = ttk.Combobox(input_frame, textvariable=status_var,
                           values=["Pending", "Completed"], font=("Segoe UI", 12), width=18)
status_menu.grid(row=0, column=3, padx=15, pady=10)

tk.Label(input_frame, text="Priority:", **label_style).grid(row=1, column=2, padx=15, pady=10)
priority_menu = ttk.Combobox(input_frame, textvariable=priority_var,
                             values=["Low", "Medium", "High"], font=("Segoe UI", 12), width=18)
priority_menu.grid(row=1, column=3, padx=15, pady=10)

# ---------- Buttons ----------

button_frame = tk.Frame(root, bg="#0f172a")
button_frame.pack(pady=15)

tk.Button(button_frame, text="Add", font=("Segoe UI", 13, "bold"),
          bg="#22c55e", fg="white", width=12, command=add_assignment).grid(row=0, column=0, padx=15)

tk.Button(button_frame, text="Delete", font=("Segoe UI", 13, "bold"),
          bg="#ef4444", fg="white", width=12, command=delete_assignment).grid(row=0, column=1, padx=15)

tk.Button(button_frame, text="Save & Export", font=("Segoe UI", 13, "bold"),
          bg="#3b82f6", fg="white", width=15, command=export_excel).grid(row=0, column=2, padx=15)

tk.Button(button_frame, text="Reset", font=("Segoe UI", 13, "bold"),
          bg="#840bf5", fg="white", width=12, command=reset_fields).grid(row=0, column=3, padx=15)

# ---------- Table ----------

style = ttk.Style()
style.theme_use("default")

style.configure("Treeview",
                background="#1f2937",
                foreground="white",
                rowheight=32,
                fieldbackground="#1f2937",
                font=("Segoe UI", 12))

style.configure("Treeview.Heading",
                font=("Segoe UI", 13, "bold"),
                background="#374151",
                foreground="white")

tree_frame = tk.Frame(root)
tree_frame.pack(pady=20)

columns = ("Name", "Subject", "Deadline", "Status", "Priority", "Days Left")

tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=10)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor="center")

tree.pack()

root.mainloop()
