def make_strong_password(phrase):
 #تنظيف النص و تجهيزه   
    clean_phrase = phrase.strip()
#إستبدال الحروف برموز و أرقام
    password = clean_phrase.replace("a", '@').replace("A", "@")
    password = password.replace("s", "$").replace("S", "$")
    password = password.replace("i", "1").replace("I", "1")
    password = password.replace("o", "0").replace("O","0")
# استبدال المسافات
    password = password.replace(" ", "_")
#إضافة لمسة أمان
    password = password + "2026!"
    return password
#تجربة البرنامج
user_phrase = input("enter a passphrase: ")
strong_pass = make_strong_password(user_phrase)

print("\n---generated password---")
print(f"original : {user_phrase}")
print(f"strong pass: {strong_pass}")