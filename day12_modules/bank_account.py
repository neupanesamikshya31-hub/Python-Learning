
balance = 1000


def deposit(amount):
    global balance

    if amount > 0:
        balance = balance + amount
        print("Amount deposited:", amount)
    else:
        print("Enter a valid amount!")


def withdraw(amount):
    global balance

    if amount <= 0:
        print("Enter a valid amount!")

    elif amount <= balance:
        balance = balance - amount
        print("Amount withdrawn:", amount)

    else:
        print("Insufficient balance!")


def show_balance():
    print("Current balance:", balance)


def menu():
    print("\n===== Bank Account =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")


while True:
    menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = int(input("Enter deposit amount: "))
        deposit(amount)

    elif choice == "2":
        amount = int(input("Enter withdrawal amount: "))
        withdraw(amount)

    elif choice == "3":
        show_balance()

    elif choice == "4":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")
