import os

print("=== OS Folder explorer ===")

current_dir = os.getcwd()
print(f"📂 current folder : {current_dir}\n")


files_and_folders = os.listdir(current_dir)
print(f"📃 items in this folder ({len(files_and_folders)} items):")
for item in files_and_folders:
    print(f"-{item}")

    print("\n-------------------------------------------------------------------------------------------------")


folder_name = input("enter a name for new folder to create:").strip()

if folder_name:
    if os.path.exists(folder_name):
        print(f"❌ warning: folder '{folder_name}' already exists!")
    else:
        os.mkdir(folder_name)
        print(f"✅ success! folder '{folder_name} has been created.")

else:
    print("❌ folder name cannot be ampty.")