scores = [12, 11, 20, 3, 16, 17, 13, 10, 14]
max_score = scores[0]
for score in scores:
    if score > max_score:
        max_score = score
print(f"the top mark is {max_score}")