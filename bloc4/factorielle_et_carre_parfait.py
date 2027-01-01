def factorielle(n):
    counter = 1
    for i in range(1,n+1):
        counter = i * counter
    return counter

print(factorielle(5))

############

def est_carre_parfait(nombre): 
    a = 1
    while True :
        if a * a == nombre  : 
            return True
        elif a == nombre :
            return False
        a = a + 1
            

print(est_carre_parfait(49))
