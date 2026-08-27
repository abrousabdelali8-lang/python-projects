price = input("enter the product price:")
if int(price) >= 100:
     discounted_price = int(price) - 10 
     print("discount applied! new prive:" + str(discounted_price))
else:
     print("no discount. final price:" + price)