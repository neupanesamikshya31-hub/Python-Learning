
print("========= Expense Tracker =========")

expense = []


# 1. Add Expense
def add_expense():
    try:
        expense_name = input("Enter your expense name: ")
        expense_category = input("Enter expense category: ")
        expense_amount = float(input("Enter expense amount: "))

        if expense_amount <= 0:
            print("Amount must be greater than zero!")
            return

        expense_details = {
            "name": expense_name,
            "category": expense_category,
            "amount": expense_amount
        }

        expense.append(expense_details)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount! Please enter a number.")


# 2. View Expenses
def view_expense():
    if len(expense) == 0:
        print("No expenses found!")
    else:
        print("\n========= Your Expenses =========")

        for item in expense:
            print("Name:", item["name"])
            print("Category:", item["category"])
            print("Amount: Rs.", item["amount"])
            print("-------------------------")


# 3. Calculate Total
def calculate_total():
    total = 0

    if len(expense) == 0:
        print("No expenses to calculate!")
    else:
        for item in expense:
            total = total + item["amount"]

        print("Total expense cost: Rs.", total)


# 4. Main Menu
while True:

    print("\n========= MENU =========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            add_expense()

        elif choice == 2:
            view_expense()

        elif choice == 3:
            calculate_total()

        elif choice == 4:
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-4.")

    except ValueError:
        print("Please enter a valid number!")
