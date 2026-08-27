#guess game

import random
secret_number = random.randint(1, 20)
attempts = 0 

print("=== Guess the secret number (1 to 20) ===")

while True:
    try:
        guess = int(input("enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("📈 too low! try a higher number.\n")
        elif guess > secret_number:
            print("📉 too high! try a lowe number.\n ")
        else:
            print(f"🎉 congratulations! you guessed it in {attempts} attempts!")
            break

    except ValueError:
        print("❌ invalid input! please enter a valid integer.\n")