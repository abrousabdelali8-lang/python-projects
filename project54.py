word = input("enter a word:")
# اقتطاع أول ثلاثة حروف
first_three = word[:3]
print(f"first 3 characters: {first_three}")
# عكس الكلمة
reversed_word = word[::-1]
print(f"reversed word : {reversed_word}")
# فحص التناظر
if word.lower() == reversed_word.lower():
    print("yes, it's a palindrome!")
else:
    print("no, it's not a palindrome!")