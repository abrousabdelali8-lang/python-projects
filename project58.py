filename = input("enter the filename you want to open: ")
try:
    with open(filename, "r") as file:
        content = file.read()
        print("\n --- file content ---")
        print(content)

except FileNotFoundError:
    print(f"\n❌ error : the file '{filename} does not exist! please check the name.")

print("\n program finished safely!")