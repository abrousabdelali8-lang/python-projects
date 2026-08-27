nom_ecole = "مدرسة النور"
nombre_etudiants = 0
etudiants = {}
def calculer_moyenne(notes):
    if len(notes) == 0:
        return 0
    return sum(notes) / len(notes)
while True:
    print("\n-----القائمة-----")
    print("1. اضافة طالب") 
    print("2. عرض كل الطلاب")
    print("3. حساب معدل طالب")
    print("خروج")

    choix = input("اختار رقم:")

    if choix == "1":
        nom = input("اسم الطالب")
        note = float(input("الدرجة"))
        etudiants[nom] = note
        nombre_etudiants += 1
        print("تمت الاضافة بنجاح")

    elif choix == "2":
        if len(etudiants) == 0:
            print("لا يوجد طلاب")
        else:
            print("\n قائمة الطلاب")

            for nom in etudiants.items():
                print(f"-{nom} : {note}")

    elif choix == "3":
        nome = input("اسم الطالب")
        if nom in etudiants:
            moyenne = calculer_moyenne([etudiants[nom]])
            print(f"معدل {nom} هو : {moyenne} ")
        else:
            print("الطالب غير موجود")

    elif choix == "4":
        print(f"عدد الطلاب الكلي : {nombre_etudiants}")
        print("خروج... مع السلامة")
        break

    else:
        print("اختيار خاطئ, جرب مرة أخرى")


    

