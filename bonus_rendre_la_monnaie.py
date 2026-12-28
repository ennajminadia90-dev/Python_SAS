
montant = 5686

billets_50 = montant // 50
montant = montant % 50

billets_20 = montant // 20
montant = montant % 20

pieces_10 = montant // 10
montant = montant % 10

pieces_5 = montant // 5
montant = montant % 5


pieces_1 = montant // 1
montant = montant % 1

print("Billets de 50 :", billets_50)
print("Billets de 20 :", billets_20)
print("Pièces de 10 :", pieces_10)
print("Pièces de 5 :", pieces_5)
print("Pièces de 1 :", pieces_1)
