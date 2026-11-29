a=input("taper ici la lettre :")
if len(a)!=1 :
    print("s'il vous plais saisir un seule caractére!!")
elif 'A'<=a<='Z' :
    print("la lettre est majuscule")
elif 'a'<=a<='z' :
    print("la lettre est miniscule")
else :
    print("autre caractére")