A = float(input("Entrez le nombre A :"))
B = float(input("Entrez le nombre B :"))
C = float(input("Entrez le nombre C :"))
if A == 0 or B == 0 or C == 0 :
    print("null")
else :
    test = 0
    if A < 0 :
        test = test + 1 
    if B < 0 :
        test = test + 1
    if C < 0 :
        test = test + 1    
    if test == 1 or test == 3 :
        print("negatif")
    else : 
        print("positif")    