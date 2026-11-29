a=str(input("NOM de personne 1:"))
a1=float(input("AGE de personne 1:"))
b=str(input("NOM de personne 2:"))
b1=float(input("AGE de personne 2:"))
c=str(input("NOM de personne 3:"))
c1=float(input("AGE de personne 3:"))
if a1<=0 or b1<=0 or c1<=0 :
    print("saisir un age correct s'il vous plais")
else :
    if a1>b1 and a1>c1 :
        print(f"le persoone le plus agé est {a}")
    else :
        if b1>a1 and b1>c1 :
            print(f"le personne le plus agé est {b}")
        else :
            print(f"le personne le plus agé est {c}")