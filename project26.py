numbers = [12, 13, 14, 15, 16, 17, 18, 19, 20]
max_score = numbers[0]
for num in numbers:
    if max_score < num:
        max_score = num
print(f"the highest score is: {max_score}")