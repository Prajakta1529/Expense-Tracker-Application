def show_menu():
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    note = input("Enter description: ")

    expense = {
        "date": date,
        "amount": amount,
        "category": category,
        "note": note
    }

    expenses.append(expense)
    print("Expense added successfully!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['date']} | ₹{exp['amount']} | {exp['category']} | {exp['note']}")

def total_expense(expenses):
    total = 0
    for exp in expenses:
        total += exp["amount"]

    print(f"Total Expense: ₹{total}")

expenses = []

while True:
    show_menu()
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        total_expense(expenses)
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again.")


