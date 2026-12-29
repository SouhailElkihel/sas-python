volume = float(input("Volume en m³ :"))
montant = 0 
if volume < 0 :
    print("erreur")
elif volume <= 6 : 
    montant = volume * 2
elif volume <= 20 : 
    montant = 12 + (volume - 6) * 5 
else : 
    montant = 6 * 2 + 14 * 5 + (volume - 20 ) * 8

print(f"a payer : {montant:.2f}DH")