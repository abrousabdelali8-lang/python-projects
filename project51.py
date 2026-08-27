def analyze_grades(grades_dict):
    scores = list(grades_dict.values())
    max_score = max(scores)
    min_scores = min(scores)
    avg_score = sum(scores) / len(scores)
    return max_score, min_scores, avg_score

students = {}

print("=== student grade system ===")

while True:
    name = input("enter student name (or 'done' to finish): ")

    if name.lower() == "done":
        break

    score = float(input(f"enter grade for {name}:"))
    students[name] = score

    if len(students) > 0:
        highest, lowest, average = analyze_grades(students)

        print("\n--- summry report ---")
        print(f"total students: {len(students)}")
        print(f"hifgest grade: {highest}")
        print(f"lowest grade: {lowest}")
        print(f"average grade: {average: .2f}")

    else:
        print("no data entered !")
