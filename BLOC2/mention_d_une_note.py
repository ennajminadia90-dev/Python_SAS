Note = float(input("entrer votre note sur 20 : "))

if Note < 0 or Note > 20:
    print("Note invalide")
elif Note >= 16:
    print("Très bien")
elif Note >= 14:
    print("Bien")
elif Note >= 12:
    print("Assez bien")
elif Note >= 10:
    print("Passable")
else:
    print("Non admis")