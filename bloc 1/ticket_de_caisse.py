article = input("entre article : ")
prix = float(input("entre prix : "))
quantite = int(input("entre quantité : "))
pourcentage = float(input("entre pourcentage % : "))


total = quantite * prix 
remise = (total * pourcentage)/100
payer = total- remise



print (f" le total {total:.2f}DH, la remise {remise:.2f}DH , et le prix à payer {payer:.2f}DH")