
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import os

FILE = "expenses.json"

# Load saved transactions
def load_data():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

# Save transactions
def save_data():
    with open(FILE, "w") as file:
        json.dump(transactions, file, indent=4)

transactions = load_data()

# Add transaction
def add_transaction():
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            messagebox.showerror("Error", "Enter a positive amount!")
            return

        category = category_entry.get().strip()
        description = description_entry.get().strip()
        transaction_type = type_box.get()

        if not category or not transaction_type:
            messagebox.showerror("Error", "Fill all required fields!")
            return

        transaction = {
            "type": transaction_type,
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        }

        transactions.append(transaction)
        save_data()
        refresh_table()
        update_balance()

        amount_entry.delete(0, tk.END)
        category_entry.delete(0, tk.END)
        description_entry.delete(0, tk.END)

        messagebox.showinfo("Success", "Transaction added!")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid amount!")

# Update financial summary
def update_balance():
    income = sum(
        t["amount"] for t in transactions
        if t["type"] == "Income"
    )

    expense = sum(
        t["amount"] for t in transactions
        if t["type"] == "Expense"
    )

    balance_label.config(
        text=f"Income: ₹{income:.2f}  |  "
             f"Expenses: ₹{expense:.2f}  |  "
             f"Balance: ₹{income-expense:.2f}"
    )

# Refresh transaction table
def refresh_table():
    for item in table.get_children():
        table.delete(item)

    for t in transactions:
        table.insert(
            "",
            tk.END,
            values=(
                t["date"],
                t["type"],
                t["amount"],
                t["category"],
                t["description"]
            )
        )

# Main window
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("900x600")
root.configure(bg="#172033")

# Heading
heading = tk.Label(
    root,
    text="SMART EXPENSE TRACKER",
    font=("Arial", 22, "bold"),
    bg="#172033",
    fg="white"
)
heading.pack(pady=20)

# Input frame
frame = tk.Frame(root, bg="#263449", padx=15, pady=15)
frame.pack(padx=20, fill="x")

tk.Label(frame, text="Type", bg="#263449", fg="white").grid(row=0, column=0)
type_box = ttk.Combobox(
    frame, values=["Income", "Expense"], state="readonly"
)
type_box.grid(row=1, column=0, padx=8)
type_box.set("Expense")

tk.Label(frame, text="Amount", bg="#263449", fg="white").grid(row=0, column=1)
amount_entry = tk.Entry(frame)
amount_entry.grid(row=1, column=1, padx=8)

tk.Label(frame, text="Category", bg="#263449", fg="white").grid(row=0, column=2)
category_entry = tk.Entry(frame)
category_entry.grid(row=1, column=2, padx=8)

tk.Label(frame, text="Description", bg="#263449", fg="white").grid(row=0, column=3)
description_entry = tk.Entry(frame)
description_entry.grid(row=1, column=3, padx=8)

# Add button
add_button = tk.Button(
    frame,
    text="Add Transaction",
    command=add_transaction,
    bg="#16A085",
    fg="white",
    font=("Arial", 10, "bold")
)
add_button.grid(row=2, column=0, columnspan=4, pady=15)

# Financial summary
balance_label = tk.Label(
    root,
    text="",
    font=("Arial", 13, "bold"),
    bg="#172033",
    fg="#2ECC71"
)
balance_label.pack(pady=15)

# Transaction table
columns = ("Date", "Type", "Amount", "Category", "Description")

table = ttk.Treeview(
    root, columns=columns, show="headings", height=12
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=160)

table.pack(padx=20, fill="both", expand=True)

# Initial display
refresh_table()
update_balance()

root.mainloop()
