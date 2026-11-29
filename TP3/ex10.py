for i in range(1, 99999999999999999999999999):
    s=0
    a=str(i)
    for j in a:
        m=1
        for k in range(1,int(j)+1):
           m*=k
        s+=m
    if int(a)==s:
        print(f"le nombre est egale la somme des factorielles de ses chiffres{a}")
    
