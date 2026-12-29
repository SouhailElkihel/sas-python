note = float(input("entrez votre note :"))
if note < 0 or note > 20 :
    print("note invalid")
elif note >= 16 :
    print("Très bien")
elif note >= 14 :
    print("Bien")
elif note >= 12 :
    print("assez bien") 
elif note >= 10 :
    print("passable")
else :
    print("non admis")