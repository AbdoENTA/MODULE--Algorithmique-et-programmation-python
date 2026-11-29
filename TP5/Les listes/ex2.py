F=[72, 75, 80, 78, 85, 90, 76, 82]
print("Un appareil de surveillance enregistre les fréquences cardiaques suivantes (en battements par minute) :" , F)
F+=[int(input("Entrez une fréquence cardiaque à ajouter à la liste : "))]
F=sorted(F)
print(F)
F=sorted(F, reverse=True)
print(F)
g=F.count(80)
print("Le nombre de fréquences cardiaques égales à 80 est :", g)
k=F.count(90)
if k>0:
    print("La fréquence cardiaque 90 est présente dans la liste.")
else:
    print("La fréquence cardiaque 90 n'est pas présente dans la liste.")
h=[]
for i in range(len(F)):
    if F[i]>80:
        h+=[F[i]]
print("Liste des fréquences cardiaques supérieures à 80 :", h)
p=0
for j in range(len(F)):
    p+=F[j]
p=p/len(F)
print(f"La fréquence cardiaque moyenne est : {p:.2f}")
