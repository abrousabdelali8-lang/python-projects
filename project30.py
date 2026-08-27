scores = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
passed_count = 0
for score in scores:
    if score >= 50:
       passed_count = passed_count + 1
print(f"the winers number is: {passed_count}")