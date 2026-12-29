# la condition if & else 
age = 18
if age >= 18:
    print("majeur")
else:
    print("mineur")

# la condition if, elif & else avec le symble de comparaison ==
note = int(input("Entrez votre note: "))
if note == 10:
    print("Montion Passable")
elif note == 12:
    print("Montion Assez Bien")
elif note == 15:
    print("Montion Bien")
else:
    print("Montion Trés Bien")

# Deux condition à la fois 

Note = 13
print(Note >= 0 and Note <= 20)
print(Note < 0 or Note > 20)

# comparer avec un seuil

print("Sueil: ", 17 >= 18)
print("Sueil: ", 18 >= 18)
print("Sueil: ", 19 >= 18)