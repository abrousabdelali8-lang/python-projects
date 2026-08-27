while True:
    try:
        user_input = input("enter a number: ")
        number = float(user_input)

        square =  number ** 2
        print(f"success! the square of {number} is {square}")
        break

    except ValueError:
        print("❌ invalid input! that was not a number. please try again. \n")

print("program ended successfully! ")