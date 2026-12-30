

volume = float(input("Volume de votre consommation : "))

if volume < 0:
    print("Erreur : volume négatif")

elif volume <= 6:
    a_payer = volume * 2
    print(f"À payer : {a_payer:.2f} DH")
elif volume <= 14:
     a_payer = volume * 5
     print(f"À payer : {a_payer:.2f} DH")
else:
    a_payer = (6 * 2) + (14 * 5) + ((volume - 20) * 8)
    print(f"À payer : {a_payer:.2f} DH")


