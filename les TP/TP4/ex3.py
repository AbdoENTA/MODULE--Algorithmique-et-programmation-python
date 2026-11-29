a=input("saisir une chaine de caractére : ")
b=a.lower()
for j in b:
    break
k=0
for i in b :
    if j==i :
        k+=1
    else :
        print(f"{k}{j}",end="")
        j=i
        k=1
print(f"{k}{j}",end="")
