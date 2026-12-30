
A = int(input("Entrer A: "))
B = int(input("Entrer B: "))
C = int(input("Entrer C: "))

if  A == 0 or B == 0 or C == 0:
    print("Produit nul")
else:
    if A < 0 and B < 0 and C < 0:
        print("Produit Négatif ")
    elif A < 0 and B > 0 and C > 0:
        print("Produit Négatif")
    elif A > 0 and B < 0 and C > 0:
        print("Produit Négatif")
    elif A > 0 and B > 0 and C < 0:
        print("Produit Négatif")
    else:
        print("Produit positif")






