import os
from datetime import datetime

file_name = "notes.txt"

def add_note():
    note = input("\nenter your note here: ")
    if note:
        now = datetime.now().strftime("%Y-%m-%d $H:%M:%S")
        with open(file_name, "a", encoding="utf-8") as file:
            file.write(f"[{now}] {note}\n")

        print("✅ note saved successfully!")
    else:
        print("❌ note cannot be empty!")

def read_notes():

    if not os.path.exists(file_name):
        print("\n❌ no notes saved yet. ")
        return

    print("\n📃 saved notes ---")
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()
        print(content.strip() if content else "the file is empty.")

def main():
    while True:
        print("\n=== notes manager ===")
        print("1. add a new note")
        print("2. view all notes")
        print("3. exit")

        choice = input("choose option (1-3): ").strip()

        if choice == "1":
            add_note()
        elif choice == "2":
            read_notes()
        elif choice == "3":
            print("goodbye! 🖐")
            break
        else:
            print("❌ invalid choice, please try again.")
if __name__ == "__main__":
    main()