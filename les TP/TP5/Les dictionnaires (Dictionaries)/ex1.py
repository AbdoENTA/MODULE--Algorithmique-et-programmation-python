P={
    "Identifiant" : "P001",
    "Nom" : "Ahmed",
    "Age" : 25,
    "Taille": "1.75m" ,
    "Poids" : "70.5 kg" ,
    "Groupe sanguin" : "O+",
    }
print(P)
print(P.get("Nom"))
print(P.get("Age"))
print(P.get("Groupe sanguin"))
P["Poids"]="72.0 kg"
P["sexe"]="M"
del P["Taille"]
print(P.keys())
print(P.values())


for cle, valeur in P.items():
    print(cle, ":", valeur)
