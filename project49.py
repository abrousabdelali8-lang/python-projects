def apply_discount(price, discount = 10):
    discount_amount = price * (discount / 100)
    final_price = price - discount_amount
    return final_price

item1 = apply_discount(50)
print(f"Item 1 (default 10% discount): ${item1}")

item2 = apply_discount(200, 25)
print(f"Item 2 (custom 25% discount): ${item2}")

user_price = float(input("\n enter product price: "))
user_discount = float(input("enter discount percetage: "))

final = apply_discount(user_price, user_discount)
print(f"final price after {user_discount}% discount: %{final}")
