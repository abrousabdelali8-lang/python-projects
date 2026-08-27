price = input("enter the totel price:")
has_card = input("do you have a membership card? (yes/no):")
price = float(price)
has_card = has_card.lower()
if price > 100 and has_card == "yes":
    #خصم 20% يعني الضرب في 0.8
    new_price = price * 0.8
    print("congatulations! you get a 20% discount! 🎉") 
    print("your new price is:", new_price)
else:
    print("sorry, no discount applicable. 📃")