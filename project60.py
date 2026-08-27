total = 0
valid_numbers_count = 0

try:
    with open ("data.txt", "r") as file:
        for line in file:
            clean_line = line.strip()

            try:
                number = float(clean_line)
                total += number 
                valid_numbers_count += 1

            except ValueError:
                print(f"❌ skipped invalid data: '{clean_line}'")

    print("\n--- summary ---")
    print(f" valid numbers found : {valid_numbers_count}")
    print(f"total sum : {total}")

except FileNotFoundError:
    print("❌ error: 'data.txt' file was not found. please create it first!")