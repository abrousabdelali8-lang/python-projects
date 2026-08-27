while True:
    number = int(input("enter a positive number (0 to quit): "))
    if number == 0:
        print("goodbye!")
        break

    if number < 0: 
        print("negative numbers are skipped!")
        continue

    print(f"square of {number} is: {number ** 2}")