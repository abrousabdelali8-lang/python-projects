import csv

total_grades = 0
student_count = 0

try:
    with open("students.csv", "r") as file:
        reader = csv.reader(file)

        header = next(reader)

        print("===student grades ===")
        for row in reader:
            name = row[0]
            subject = row[1]
            grade = float(row[2])
            print(f"student: {name} | subject: {subject} | grade: {grade}")

            total_grades += grade
            student_count += 1

    if student_count > 0:
        average = total_grades / student_count
        print(f"\nAverage grade: {average:.2f}")

except FileNotFoundError:
    print("❌ error: 'students.csv' file not found!")
