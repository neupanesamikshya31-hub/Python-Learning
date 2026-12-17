
cart = []
total = 0


def show_products():
    print("\n========== AVAILABLE PRODUCTS ==========")
    print("1. Laptop       - Rs. 75000")
    print("2. Headphones   - Rs. 2500")
    print("3. Keyboard     - Rs. 1800")
    print("4. Mouse        - Rs. 1000")
    print("5. Back to Menu")


def add_to_cart(choice):
    global total

    products = {
        "1": ("Laptop", 75000),
        "2": ("Headphones", 2500),
        "3": ("Keyboard", 1800),
        "4": ("Mouse", 1000)
    }

    if choice in products:
        name, price = products[choice]

        cart.append({
            "name": name,
            "price": price
        })

        total += price
        print(name, "added to cart successfully!")

    else:
        print("Invalid product selection!")


def view_cart():
    if len(cart) == 0:
        print("\nYour cart is empty.")
    else:
        print("\n========== YOUR SHOPPING CART ==========")

        for item in cart:
            print(item["name"], "- Rs.", item["price"])

        print("----------------------------------------")
        print("Total Amount: Rs.", total)


def checkout():
    if len(cart) == 0:
        print("\nYour cart is empty. Add products first.")
    else:
        print("\n========== FINAL BILL ==========")

        for item in cart:
            print(item["name"], "- Rs.", item["price"])

        print("--------------------------------")
        print("Grand Total: Rs.", total)
        print("Thank you for shopping with us!")


def menu():
    print("\n========== SHOPPING CART SYSTEM ==========")
    print("1. View Products")
    print("2. View Shopping Cart")
    print("3. Checkout")
    print("4. Exit")


while True:
    menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        show_products()

        product_choice = input("Select a product (1-5): ")

        if product_choice == "5":
            continue

        add_to_cart(product_choice)

    elif choice == "2":
        view_cart()

    elif choice == "3":
        checkout()

    elif choice == "4":
        print("Thank you for visiting our store!")
        break

    else:
        print("Invalid choice! Please try again.")
