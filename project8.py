day = input("enter the day of the week:")
#لتحويل النص للحروف الصغيرة حتى لا يحدث خطأ
day = day.lower()
if day == "friday" or day == "saturday":
    print("it's the weekend! time to relax 🎉")
elif day == "sunday" or day == "monday" or day == "tuesday" or day == "wednesday" or day == "thursday":
    print("it's a workday! keep going 💻")
else:
    print("invalid day name! ❌")