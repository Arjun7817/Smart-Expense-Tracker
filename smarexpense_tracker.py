
import json
import csv
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_data():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved data.")
    return []


def save_data(transactions):
    with open(DATA_FILE, "w") as file:
        json.dump(transactions, file, indent=4)


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: ₹"))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return round(amount, 2)
        except ValueError:
            print("Please enter a valid number.")


def add_transaction(transactions):
    print("\n--- ADD TRANSACTION ---")

    transaction_type = input("Type (income/expense): ").lower()

    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type!")
        return

    amount = get_amount()
    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter description: ").strip()

    transaction = {
        "id": max([t["id"] for t in transactions], default=0) + 1,
        "type": transaction_type,
        "amount": amount,
        "category": category.title(),
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    transactions.append(transaction)
    save_data(transactions)

    print("\nTransaction added successfully!")


def view_transactions(transactions):
    print("\n--- TRANSACTION HISTORY ---")

    if not transactions:
        print("No transactions found.")
        return

    for t in transactions:
        print(
            f"ID: {t['id']} | {t['date']} | "
            f"{t['type'].upper()} | ₹{t['amount']:.2f} | "
            f"{t['category']} | {t['description']}"
        )


def show_balance(transactions):
    income = sum(
        t["amount"] for t in transactions
        if t["type"] == "income"
    )

    expenses = sum(
        t["amount"] for t in transactions
        if t["type"] == "expense"
    )

    print("\n--- FINANCIAL SUMMARY ---")
    print(f"Total Income:   ₹{income:.2f}")
    print(f"Total Expenses: ₹{expenses:.2f}")
    print(f"Remaining:      ₹{income - expenses:.2f}")


def category_summary(transactions):
    print("\n--- EXPENSE BY CATEGORY ---")

    categories = {}

    for t in transactions:
        if t["type"] == "expense":
            category = t["category"]
            categories[category] = (
                categories.get(category, 0) + t["amount"]
            )

    if not categories:
        print("No expenses recorded.")
        return

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")


def search_transactions(transactions):
    keyword = input("Enter category or description to search: ").lower()

    results = [
        t for t in transactions
        if keyword in t["category"].lower()
        or keyword in t["description"].lower()
    ]

    print("\n--- SEARCH RESULTS ---")

    if not results:
        print("No matching transactions.")
        return

    for t in results:
        print(
            f"ID: {t['id']} | {t['date']} | "
            f"{t['type']} | ₹{t['amount']:.2f} | "
            f"{t['category']} | {t['description']}"
        )


def delete_transaction(transactions):
    view_transactions(transactions)

    if not transactions:
        return

    try:
        transaction_id = int(input("\nEnter transaction ID to delete: "))

        for t in transactions:
            if t["id"] == transaction_id:
                transactions.remove(t)
                save_data(transactions)
                print("Transaction deleted successfully!")
                return

        print("Transaction ID not found.")

    except ValueError:
        print("Please enter a valid ID.")


def export_csv(transactions):
    if not transactions:
        print("No transactions to export.")
        return

    with open("expense_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "id", "type", "amount",
                "category", "description", "date"
            ]
        )

        writer.writeheader()
        writer.writerows(transactions)

    print("Report exported as expense_report.csv!")


def main():
    transactions = load_data()

    while True:
        print("\n" + "=" * 38)
        print("       SMART EXPENSE TRACKER")
        print("=" * 38)

        print("1. Add Income / Expense")
        print("2. View Transactions")
        print("3. View Financial Summary")
        print("4. Expense Category Summary")
        print("5. Search Transactions")
        print("6. Delete Transaction")
        print("7. Export Report to CSV")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_transaction(transactions)

        elif choice == "2":
            view_transactions(transactions)

        elif choice == "3":
            show_balance(transactions)

        elif choice == "4":
            category_summary(transactions)

        elif choice == "5":
            search_transactions(transactions)

        elif choice == "6":
            delete_transaction(transactions)

        elif choice == "7":
            export_csv(transactions)

        elif choice == "8":
            print("Thank you for using Smart Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
