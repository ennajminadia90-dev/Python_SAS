# Calculer le total
total = 0

for n in range(1, 4):
    total = total + n
    print(n, total)


# Calculer le total sans total = total + n
total = 0

for n in range(1, 4):
    print(n, total)

# De 1 à 10 : saute 4 et s'arrêter à 8 
for n in range(1, 11):
    
    if n == 4:
        continue

    if n == 8:
        break

    print(n)

# demande un mot jusqu’à ce que l’on tape « stop »
while True: 
    
    mot = input("Entrez un mot : ")

    if mot == "stop":
        break

    print("Vous avez écrit :", mot)

print("Fin du programme")


