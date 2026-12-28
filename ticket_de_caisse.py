# facture du ticket de caisse
prix = 12.5
quantité = 3
Total = prix * quantité
remise = Total * 0.1
Net_à_payer = Total - remise
print(f"Total : {Total:.2f} DH")
print(f"Remise : {remise:.2f} DH")
print(f"Net à payer : {Net_à_payer:.2f} DH")