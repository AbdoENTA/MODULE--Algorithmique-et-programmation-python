b=input("tester un seule nombre (s) ou plusieurs nombres (p) d'Armstrong :")
if b=="s":
    a=int(input("saisir un nombre entier: "))
    k=len(str(a))
    s=0
    for i in str(a):
        j=int(i)**k
        s+=j
    if s==a:
        print("le nombre est un nombre d'Armstrong")
elif b=="p":
    a=int(input("tester les nombres de 1 jusqu'à: "))
    print("les nombres d'Armstrong sont :", end="")
    for j in range(1, a+1):
        k=len(str(j))
        s=0
        for i in str(j):
            l=int(i)**k
            s+=l
        if s==j:
            print(f"{j:4d}", end="\t")
else:
    print("s'il vous plais saisir 's' pour tester un seul nombre ou 'p' pour tester plusieurs nombres d'Armstrong")