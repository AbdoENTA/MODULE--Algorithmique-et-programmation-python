patient = ("P001", "Ahmed", 25, 1.75, 70.5)
key=("ID", "Nom", "Age", "Taille", "Poids")
for i in range(len(patient)):
    print(f"{key[i]} : {patient[i]}")
l=patient.count("Ahmed")
if l>0:
    print("le patient Ahmed est present")
#dans les tuples  il n a pas d'acces pour modifier ou ajouter ou eliminer
