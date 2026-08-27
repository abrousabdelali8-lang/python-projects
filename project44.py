user_input = ""
while user_input != "exit":
    user_input = input("write ('exit') to go out:")
    if user_input != "exit":
        print(f"you wrote: {user_input}")
print("see you!")