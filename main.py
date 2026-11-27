
# Student Expense Tracker

expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added successfully!")


def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n--- Your Expenses ---")

    for expense in expenses:
        print(
            f"{expense['name']} | "
            f"₹{expense['amount']} | "
            f"{expense['category']}"
        )


def total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expenditure: ₹{total:.2f}")


def main():
    while True:
<<<<<<< HEAD
        print("\n===== STUDENT EXPENSE TRACKER - MONTHLY EDITION =====")
=======
        print("\n===== STUDENT EXPENSE TRACKER - BUDGET EDITION =====")
>>>>>>> feature/add-budget
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("Thank you for using Student Expense Tracker!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
