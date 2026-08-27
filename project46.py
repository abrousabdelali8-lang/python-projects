cart = {}
while True:
    item = input("enter ietm name (or 'done' to finish:)")

    if item.lower() == "done":
        break

    price = float(input(f"inter price for {item}: "))
    cart[item] = price

print("\n--- shopping list ---")
for item, price in cart.items():
    print(f"-{item}: ${price}$")

total = sum(cart.values())
print(f"total cost: ${total}$")