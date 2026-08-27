students = [
    {"name": "abdelali", "score": 100 },
    {"name": "chouaib", "score": 76},
    {"name": "ahmed", "score": 49}
]
def check_status(score):
    if score >= 50:
        return "pass"
    else:
        return "fail"
for student in students:
    status = check_status(student["score"])
    print(f"student: {student["name"]} | score: {student["score"]} | status: {status}")