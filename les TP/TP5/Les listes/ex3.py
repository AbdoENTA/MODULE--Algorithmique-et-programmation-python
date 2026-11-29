equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print("les equipes sont :",equip)
equip.append("Défibrillateur")
equip.remove("Scanner")
l=equip.count("ECG")
if l>0:
    print("l'equipement ECG est presente")
else:
    print("l'equipement ECG n'est pas presente")

for i in range (len(equip)):
    k=[]
    k=list(equip[i])
    s=0
    for j in range(len(k)):
        if k[j]==" ":
            s+=0
        else:
            s+=1
    if s>8:
        print("l'equipement",equip[i],"est superieur a 8 caracteres")
z=len(equip)
print("le nombre d'equipements est :",z)
z=equip.copy()
print(equip,"\n",z)

   