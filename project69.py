import re

print("=== smart Email validator ===")

#النمط المخصص للتحقق من البريد الإلكتروني
pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

user_email = input("enter your email address:\n ").strip()

if re.match(pattern, user_email):
    print(f"✅ success! '{user_email} is a valid email address.")
else:
    print(f"❌ invalid! '{user_email}' does not follow the correct email format.")