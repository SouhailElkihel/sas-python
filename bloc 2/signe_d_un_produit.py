pre_number = int(input("entrez premiere number :"))
deux_number = int(input("entrez deuxieme number :"))
if (pre_number < 0 and deux_number < 0) or (pre_number > 0 and deux_number > 0) :
    print("produit positif")
elif  pre_number == 0 or deux_number == 0 :
    print("null")
else:
    print("produit negatif")        