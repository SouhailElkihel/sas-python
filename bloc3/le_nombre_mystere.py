compteur = 1
while True :
    nomber = int(input("entrez un nombre :"))

    if nomber > 37 :
        print("Trop grand")
        compteur += 1

    elif nomber < 37 :
        print("Trop petit")
        compteur += 1

    else :
         print(f"Bravo, trouvé en {compteur} essais")
