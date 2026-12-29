prix = int(input("Prix au compteur :"))
heure = int(input("Heure (0 à 23) :"))


if heure >= 0 and prix > 0:
    if heure == 24 :
        print("erreur")
    elif heure >= 20 or heure < 6:
        print(f"prix a payer {prix * 1.5:.2f}")

    else :
        print(f"prix a payer {prix:.2f}")

else :
    print("erreur")

