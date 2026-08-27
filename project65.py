import math 
print("=== advanced math calculator ===")
print("1.  square root")
print("2.  factorial n!")
print("3.  power")
print("4.  matural logarithm ln")

try:
    choice = int(input("\nchoose an operation (1-4):\n"))

    if choice == 1:
        num = float(input("enter a positive number:\n"))
        if num < 0:
            print("❌ cannot calculate square root of the negative numbers!")
        else:
            result = math.sqrt(num)
            print(f"square root of {num} = {result:.4f}")

    elif choice == 2:
        num = float(input("enter a non-negative integer:\n"))
        if num < 0:
            print("❌ factorial is not defined for negative numbers!")
        else:
            result = math.factorial(num)
            print(f"{num}! = {result}")

    elif choice == 3:
        base = float(input("enter base (X):\n"))
        exp = float(input("enter exponent (y):\n"))
        result = math.pow(base, exp)
        print(f"{base}^{exp} = {result}")

    elif choice == 4:
        num = float(input("enter a number > 0:\n "))
        if num <= 0:
            print("❌ logarirthm is defined only for positive numbers!")
        else:
            result = math.log(num)
            print(f"ln{num} = {result:.4f}")

    else:
        print("❌ invalid choice! please select 1, 2, 3 or 4.")

except ValueError:
    print("❌ invalid input! please enter numbers only.")