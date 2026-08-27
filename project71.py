import os
import shutil

print("=== automatic file organizer ===")

current_dir = os.getcwd()
target_folder = os.path.join(current_dir, "text_files")

if not os.path.exists(target_folder):
    os.mkdir(target_folder)
    print("📁 created directory :'text_files'")

files = os.listdir(current_dir)
moved_count = 0

for file in files:

    if file.endswith(".txt"):
        source_path = os.path.join(current_dir, file)
        destination_path = os.path.join(target_folder, file)

        shutil.move(source_path, destination_path)
        print(f"moved: {file} ----> text_files/")
        moved_count +=1

print(f"\n✅ organization complete! moved {moved_count} text file(s).")