sentence = input("enter a full sentence :")
#تقسيم النص إلى قائمة من الكلمات
words_list = sentence.split()
#حساب عدد الكلمات
word_count = len(words_list)
print(f"total words : {word_count}")
#إعادة دمج الكلمات بشرطات بينها 
dashed_sentense = "-".join(words_list)
print(f"dashed version: {dashed_sentense}")