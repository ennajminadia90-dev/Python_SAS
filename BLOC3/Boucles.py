# la boucle for permet de répéter un bloc d'instructions un nombre déterminé de fois
for n in range(1, 4):
    print("tour", n)

# la boucle while permet de répéter un bloc d'instructions tant qu'une condition est vraie
n = 1
while n <= 3:
    n = n + 1
print("n à la sortie :", n)

# le calcul de la somme 
total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)

# Sauter un tour ou sortir de la boucle 
for n in range(1, 8):
    if n == 3:
        continue
    if n == 6:
        break
    print(n)
    