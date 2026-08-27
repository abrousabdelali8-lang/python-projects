secret_number = 7
guess = input("guess the secret number(between 1 and 10): ")
if int(guess) == secret_number:
    print("congratulations! you guessed it right!👏")
else:
    print("wrong guess! try again next time.💔")