# demander le nombre de départ
nombre = int(input("Le nombre de départ : "))
# préparer les compteurs
etape = 0
maximum = nombre
# Les calculs
while nombre != 1:

    if nombre % 2 == 0:
        nombre = nombre // 2
    else:
        nombre = nombre * 3 + 1

    etape += 1
    
    if nombre > maximum:
        maximum = nombre
print("Nombre d'étapes :", etape)
print("Maximum rencontré :", maximum)
