equipements = {"ECG001": "Fonctionnel",
               "IRM001": "En maintenance",
               "SCN001": "Fonctionnel",
               "ECH001": "Hors service"}
print(equipements)
print(equipements.get("IRM001"))
equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] ="En maintenance"
del equipements["SCN001"]
f=[]
s=0
for key ,value in equipements.items() :
    if value == "Fonctionnel" :
        f.append(key)
        s+=1
print("les equipements fonctionnels sont :",f)
print("le nombre des equipements fonctionnels est :" ,s)


