a=int(input("entrer un nombre: "))
if a>0:
    d=a//2
    s=0
    for i in range(1, d+1):
        if a%i==0:
            s+=i
    if s==a:
        print("le nombre est parfait")
    else:
        print("le nombre n'est pas parfait")
else:
    print("veuillez entrer un nombre positif")