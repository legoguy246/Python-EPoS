# CLI EPoS (Electronic Point of Sale) Program - Version 1.1
# This program simulates a simple bar till system in the terminal

# -----------------------------
# ITEM DATABASE (dictionary)
# -----------------------------
# Each item has:
# - quantity (stored as a string)
# - price (stored as a string)
Items = {
    "Beer": {"quantity": '0', "price": '2.00'},
    "Wine": {"quantity": '0', "price": '5.00'},
    "Lemonade": {"quantity": '0', "price": '1.00'},
    "J20": {"quantity": '0', "price": '1.20'},
    "Prosecco": {"quantity": '0', "price": '6.50'},
    "Water": {"quantity": '0', "price": '0.50'},
    "Crisps": {"quantity": '0', "price": '0.99'},
    "Misc": {"quantity": '0', "price": '1.00'}
}

# -----------------------------
# FUNCTION: reset all quantities
# -----------------------------
# Sets every item quantity back to 0
def reset_quant():
    for item in Items:
        Items[item]['quantity'] = '0'

# -----------------------------
# PROGRAM START MESSAGE
# -----------------------------
print("Bar EPoS System\n----------------------------------------------------------------")

# -----------------------------
# MAIN PROGRAM LOOP
# -----------------------------
# Keeps the program running until EXIT is typed
while True:
    # Display available item names
    print("Items:", Items.keys())

    # Ask user what they want to do / add
    Item = input("Please write the name of the Item you would like: ")

    # -----------------------------
    # REMOVE ITEM MODE ("rm")
    # -----------------------------
    if Item == "rm":
        print("Items:", Items.keys())
        rmItem = input("Which item would you like to remove? ")

        if rmItem in Items:
            # Safely convert quantity to an integer
            try:
                current_qty = int(Items[rmItem]['quantity'])
            except Exception:
                current_qty = 0

            # Ask how many to remove
            remove_qty = int(
                input(f"How many '{rmItem}' would you like to remove? (current {current_qty}): ")
            )

            # If removing all or more → delete item entirely
            if remove_qty >= current_qty:
                del Items[rmItem]
                print(f"Removed all '{rmItem}'.")
            else:
                # Otherwise just reduce the quantity
                Items[rmItem]['quantity'] = str(current_qty - remove_qty)
                print(f"Removed {remove_qty} '{rmItem}'. Remaining: {Items[rmItem]['quantity']}")
        else:
            print("Item not found.")

    # -----------------------------
    # CONFIRM ORDER & PAYMENT
    # -----------------------------
    elif Item == "Confirm":
        print("Here is your order summary:")
        any_items = False

        # Loop through all items and show those with quantity > 0
        for key, value in Items.items():
            try:
                qty = int(value['quantity'])
            except Exception:
                qty = 0

            if qty > 0:
                any_items = True
                print(f"{key}: {value['quantity']} @ £{value['price']} each")

        # If nothing was ordered
        if not any_items:
            print("No items in the order.")

        # -----------------------------
        # CALCULATE TOTALS
        # -----------------------------
        subtotal = sum(
            float(value['price']) * int(value['quantity'])
            for value in Items.values()
            if int(value['quantity']) > 0
        )

        service_charge = 0.30 if subtotal > 0 else 0.00
        total = subtotal + service_charge

        print(f"Subtotal: £{subtotal:.2f}")
        if service_charge > 0:
            print(f"Service charge: £{service_charge:.2f}")
        print(f"Total: £{total:.2f}")

        # -----------------------------
        # PAYMENT HANDLING
        # -----------------------------
        if total > 0:
            while True:
                method = input("Payment method (cash/card): ").strip().lower()

                # Card payment
                if method == 'card':
                    print(f"Paid by card. Total charged: £{total:.2f}")
                    break

                # Cash payment
                if method == 'cash':
                    try:
                        cash_in = float(input("Cash given: £"))
                    except Exception:
                        print("Invalid amount, try again.")
                        continue

                    if cash_in < total:
                        print(f"Insufficient cash. £{total - cash_in:.2f} still owed.")
                        continue

                    change = round(cash_in - total, 2)
                    print(f"Change to give: £{change:.2f}")
                    break

                print("Please enter 'cash' or 'card'.")
                reset_quant()

    # -----------------------------
    # EXIT PROGRAM
    # -----------------------------
    elif Item == "EXIT":
        print("Exiting the program. Goodbye!")
        break

    # -----------------------------
    # ADD / UPDATE ITEM QUANTITY
    # -----------------------------
    else:
        ItemQuantity = int(input("Please enter the quantity of the Item: "))

        # Update existing item
        if Item in Items:
            Items[Item]['quantity'] = str(ItemQuantity)
        else:
            # Create a new item if it doesn’t exist
            Items[Item] = {"quantity": str(ItemQuantity), "price": '0.00'}

        print(Items)

    # Divider for readability
    print("----------------------------------------------------------------")