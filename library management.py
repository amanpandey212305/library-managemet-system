import tkinter as tk
from tkinter import ttk
import csv
import os

FILE = "library.csv"

def init_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(["ID", "Book", "Author"])

def load():
    for item in tree.get_children():
        tree.delete(item)

    with open(FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)

        for row in reader:
            tree.insert("", tk.END, values=row)

def add_book():
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([
            eid.get(),
            ename.get(),
            eauthor.get()
        ])

    load()

def search_book():

    search_id = eid.get()

    for item in tree.get_children():
        tree.delete(item)

    with open(FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)

        for row in reader:
            if row[0] == search_id:
                tree.insert("", tk.END, values=row)

def delete_book():

    rows = []

    with open(FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)

        for row in reader:

            if len(row) > 0 and row[0] != eid.get():
                rows.append(row)

    with open(FILE, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)

    load()

init_file()

root = tk.Tk()
root.title("Library Management System")
root.geometry("900x600")

tk.Label(root, text="Book ID").pack()

eid = tk.Entry(root)
eid.pack()

tk.Label(root, text="Book Name").pack()

ename = tk.Entry(root)
ename.pack()

tk.Label(root, text="Author").pack()

eauthor = tk.Entry(root)
eauthor.pack()

tk.Button(
    root,
    text="Add Book",
    command=add_book
).pack()

tk.Button(
    root,
    text="Search Book",
    command=search_book
).pack()

tk.Button(
    root,
    text="Delete Book",
    command=delete_book
).pack()

tk.Button(
    root,
    text="Refresh",            
    command=load
).pack()

tree = ttk.Treeview(
    root,
    columns=("ID", "Book", "Author"),
    show="headings"
)

for c in ("ID", "Book", "Author"):
    tree.heading(c, text=c)

tree.pack(
    fill="both",
    expand=True
)

load()

root.mainloop()