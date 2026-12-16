balance = 1000


def deposit(amount):
    global balance
    balance = balance + amount
    print("Amount deposited:", amount)


def withdraw(amount):
    global balance
    if amount <= balance:
        balance = balance - amount
        print("Amount withdrawn:", amount)
    else:
        print("Insufficient balance!")


def show_balance():
    print("Current balance:", balance)


deposit(500)
show_balance()

withdraw(200)
show_balance()