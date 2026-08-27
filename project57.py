print("=== your saved notes ===")
# فتح الملف لقراءة الأسطر
with open("notes.txt", "r") as file:
    line_number = 2

    for line in file:
#ننظف السطر من (\n) في النهاية
        clean_line = line.strip()
        print(f"line {line_number}: {clean_line}")
        line_number += 1

