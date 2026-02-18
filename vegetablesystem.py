# Vegetable Shop System
'''
vegetables = {
    1: ("Tomato", 30),
    2: ("Potato", 20),
    3: ("Onion", 25),
    4: ("Carrot", 40),
    5: ("Beans", 50)
}

cart = {}

def show_menu():
    print("\n--- Available Vegetables ---")
    for key, value in vegetables.items():
        print(f"{key}. {value[0]} - ₹{value[1]} per kg")

def show_cart():
    if not cart:
        print("\nCart is empty.")
        return
    
    print("\n--- Your Cart ---")
    total = 0
    for name, details in cart.items():
        price, qty = details
        cost = price * qty
        total += cost
        print(f"{name} | ₹{price}/kg | {qty} kg | ₹{cost}")
    
    print(f"\nCurrent Total: ₹{total}")

while True:
    print("\n1. Add Vegetable")
    print("2. View Cart")
    print("3. Remove Vegetable")
    print("4. Reduce Quantity")
    print("5. Checkout")
    
    choice = int(input("Enter your choice: "))
    
    # ADD ITEM
    if choice == 1:
        show_menu()
        item = int(input("Enter vegetable number: "))
        
        if item in vegetables:
            name, price = vegetables[item]
            qty = float(input("Enter quantity (kg): "))
            
            if name in cart:
                cart[name][1] += qty
            else:
                cart[name] = [price, qty]
            
            print(f"{name} added to cart.")
        else:
            print("Invalid choice!")
    
    # VIEW CART
    elif choice == 2:
        show_cart()
    
    # REMOVE ITEM
    elif choice == 3:
        name = input("Enter vegetable name to remove: ")
        if name in cart:
            del cart[name]
            print(f"{name} removed from cart.")
        else:
            print("Item not found in cart.")
    
    # REDUCE QUANTITY
    elif choice == 4:
        name = input("Enter vegetable name: ")
        if name in cart:
            reduce_qty = float(input("Enter quantity to reduce: "))
            cart[name][1] -= reduce_qty
            
            if cart[name][1] <= 0:
                del cart[name]
                print("Item removed completely.")
            else:
                print("Quantity updated.")
        else:
            print("Item not found.")
    
    # CHECKOUT
    elif choice == 5:
        print("\n------ FINAL BILL ------")
        show_cart()
        print("Thank you for shopping at Fresh Mart 🛒")
        break
    
    else:
        print("Invalid option!")'''
















class VegetableShop:

    def __init__(self):
        self.vegetables = {
            1: ("Tomato", 30),
            2: ("Potato", 20),
            3: ("Onion", 25),
            4: ("Carrot", 40),
            5: ("Beans", 50)
        }
        self.cart = {}

    def show_menu(self):
        print("\n--- Available Vegetables ---")
        for key, value in self.vegetables.items():
            print(f"{key}. {value[0]} - ₹{value[1]} per kg")

    def add_item(self):
        self.show_menu()
        choice = int(input("Enter vegetable number: "))

        if choice in self.vegetables:
            name, price = self.vegetables[choice]
            qty = float(input("Enter quantity (kg): "))

            if name in self.cart:
                self.cart[name]["qty"] += qty
            else:
                self.cart[name] = {"price": price, "qty": qty}

            print(f"{name} added to cart.")
        else:
            print("Invalid choice!")

    def view_cart(self):
        if not self.cart:
            print("\nCart is empty.")
            return 0

        print("\n--- Your Cart ---")
        total = 0

        for name, details in self.cart.items():
            price = details["price"]
            qty = details["qty"]
            cost = price * qty
            total += cost
            print(f"{name} | ₹{price}/kg | {qty} kg | ₹{cost}")

        print(f"\nSubtotal: ₹{total}")
        return total

    def remove_item(self):
        name = input("Enter vegetable name to remove: ")
        if name in self.cart:
            del self.cart[name]
            print(f"{name} removed.")
        else:
            print("Item not found.")

    def reduce_quantity(self):
        name = input("Enter vegetable name: ")
        if name in self.cart:
            qty = float(input("Enter quantity to reduce: "))
            self.cart[name]["qty"] -= qty

            if self.cart[name]["qty"] <= 0:
                del self.cart[name]
                print("Item removed completely.")
            else:
                print("Quantity updated.")
        else:
            print("Item not found.")

    def checkout(self):
        print("\n------ FINAL BILL ------")
        subtotal = self.view_cart()

        gst = subtotal * 0.05
        discount = 0

        if subtotal > 500:
            discount = subtotal * 0.10

        final_total = subtotal + gst - discount

        print(f"GST (5%): ₹{gst}")
        print(f"Discount: ₹{discount}")
        print("----------------------------")
        print(f"Total Payable: ₹{final_total}")
        print("\nThank you for shopping! 🛒")


# ----------- Run Program -----------

shop = VegetableShop()

while True:
    print("\n1. Add Vegetable")
    print("2. View Cart")
    print("3. Remove Vegetable")
    print("4. Reduce Quantity")
    print("5. Checkout")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        shop.add_item()
    elif choice == 2:
        shop.view_cart()
    elif choice == 3:
        shop.remove_item()
    elif choice == 4:
        shop.reduce_quantity()
    elif choice == 5:
        shop.checkout()
        break
    elif choice == 6:
        break
    else:
        print("Invalid option!")

