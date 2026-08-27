from datetime import datetime

now = datetime.now()

print("=== date & time info ===")

formatted_now = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"currente date & time: {formatted_now}")
print(f"current year: {now.year}\n")

try:
    birth_year = int(input("enter your birth year (e.g., 2005)\n"))
    current_year = now.year

    if birth_year > current_year:
        print("❌ please enter a valid birth year!")
    else:
        age = current_year - birth_year
        print(f"🎉 you are approximately {age} year old in {current_year}! ")

except ValueError:
    print("❌ invalid input! please enter a numeric year.")