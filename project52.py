text = input("enter a sentence (try adding extra spaces): ")
#تنظيف التص من المسافات من الأطراف
clean_text = text.strip()
#استبدال الكلمات
replaced_text = clean_text.replace("bad", "good")
#تحويل التص إلى حروف كبيرة
final_text = replaced_text.upper()
print("\n---result---")
print(f"original: '{text}'")
print(f"final output: '{final_text}'")