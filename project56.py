note = input("enetr a note:")
#الكتابة في الملف
with open("notes.txt", "a") as file:
#نضيفها لتكون كل ملاحظة في سطر
    file.write(note + "\n")
print("\n---reading your notes---")
#قراءة الملف
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
