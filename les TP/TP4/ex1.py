print("test un seule nombre(s) ou plusieur nombres(p)")
a=input("saisir s ou p : ")
if a=="s":
    b=int(input("saisir le nombre : "))
    s=0
    j=b//2
    for i in range(1 , j+1) :
        k=1
        k=int(b)%i
        if k==0:
            s+=i
    if s==b:
        print(f"le nombre {b} est parfait")
    else :
        print(f"le nombre {b} n'est pas parfait")
if a=="p" :
    b=int(input("les nombre parfaits de 1 jusqu'a N="))
    t=""
    for i in range(1 , b+1) :
        s=0
        j=i//2
        for p in range(1 , j+1) :
            k=1
            k=i%p
            if k==0:
                s+=p
        if s==i:
            t+=str(s)+"_"
    print(f"les nombres parfaits sont : {t}")