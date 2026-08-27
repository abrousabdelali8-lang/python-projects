def calculate_total(price, tax_rate=0.15):
   total = price + (price * tax_rate)
   return total

price1 = calculate_total(100)
print(f"price with default tax (15%): ${price1}")

price2 = calculate_total(200, 0.05)
print(f"price with custom tax (5%): ${price2}")

