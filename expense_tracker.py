import csv
from datetime import datetime
from pathlib import Path
from collections import defaultdict

FILE = Path(__file__).with_name("expenses.csv")

def load_expenses():
    if not FILE.exists():
        return []
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def add_expense():
    date = input("Date (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(date, "%Y-%m-%d")
        category = input("Category: ").strip()
        amount = float(input("Amount: "))
        if not category or amount <= 0:
            raise ValueError
        note = input("Note: ").strip()
    except ValueError:
        print("Invalid input! Enter valid date, category and positive amount.")
        return

    exists = FILE.exists()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not exists or FILE.stat().st_size == 0:
            writer.writerow(["date", "category", "amount", "note"])
        writer.writerow([date, category, amount, note])
    print("Expense saved successfully!")

def monthly_summary():
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format!")
        return

    expenses = [e for e in load_expenses()
                if e["date"].startswith(month)]

    if not expenses:
        print("No expenses found.")
        return

    total = sum(float(e["amount"]) for e in expenses)
    categories = defaultdict(float)

    for e in expenses:
        categories[e["category"]] += float(e["amount"])

    largest = max(expenses, key=lambda e: float(e["amount"]))

    print("\nMonthly Summary")
    print("Total spent: Rs.", total)
    print("\nCategory-wise spending:")
    for category, amount in categories.items():
        print(category, ": Rs.", amount)

    print("\nLargest expense:")
    print(largest)

def main():
    while True:
        print("\nCOMMAND-LINE EXPENSE TRACKER")
        print("1. Add Expense")
        print("2. Monthly Summary")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            monthly_summary()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
