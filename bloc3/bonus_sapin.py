h = int(input("entrez un nombre :"))
etoil = 1
espace = h - 1
for i in range (1,h+1):
    print(f"{ " " * espace} {"*" * etoil} { " " * espace} ")
    etoil += 2
    espace = espace - 1
