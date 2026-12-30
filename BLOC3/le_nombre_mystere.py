secret = 37
essais = 0
while  True:
    N = int(input("Ton nombre est: "))
    essais += 1
    if N < secret:
        print("trop petit")
    elif N > secret:
        print("trop grand")
    else:
        print("Bravo, trouvé en ", essais,  "essais")
        break

        
   

      

