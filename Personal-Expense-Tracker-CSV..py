
import csv
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    try:
        with open(FILE, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load all expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Save a new expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Add expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()
        if not category:
            print("Category cannot be empty!")
            return

        description = input("Enter description: ").strip()

        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative!")
            return

        if amount == 0:
            print("Amount must be greater than zero!")
            return

        row = {
            "date": date,
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}"
        }

        save_expense(row)
        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount!")


# Display expenses
def display_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return

    print("\nDate         Category      Description       Amount")
    print("-" * 65)

    for e in expenses:
        print(
            f"{e['date']:<13}"
            f"{e['category']:<14}"
            f"{e['description']:<19}"
            f"Rs. {float(e['amount']):.2f}"
        )


# View all expenses
def view_expenses():
    expenses = load_expenses()
    print("\n===== ALL EXPENSES =====")
    display_expenses(expenses)


# Filter expenses
def filter_expenses():
    expenses = load_expenses()

    print("\n1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter choice: ")

    if choice == "1":
        category = input("Enter category: ").strip()

        result = [
            e for e in expenses
            if e["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format!")
            return

        result = [
            e for e in expenses
            if e["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    display_expenses(result)


# Expense summary
def expense_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available!")
        return

    totals = {}

    grand_total = 0

    for e in expenses:
        category = e["category"]
        amount = float(e["amount"])

        totals[category] = totals.get(category, 0) + amount
        grand_total += amount

    print("\n===== EXPENSE SUMMARY =====")

    for category, total in totals.items():
        print(f"{category:<15} Rs. {total:.2f}")

    print("-" * 30)
    print(f"Grand Total: Rs. {grand_total:.2f}")

    biggest = max(expenses, key=lambda e: float(e["amount"]))

    print("\nBiggest Expense:")
    print(biggest["description"])
    print("Amount: Rs.", biggest["amount"])


# Main menu
while True:

    print("\n================================")
    print("     PERSONAL EXPENSE TRACKER")
    print("================================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Filter Expenses")
    print("4. Expense Summary")
    print("5. Quit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        filter_expenses()

    elif choice == "4":
        expense_summary()

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
