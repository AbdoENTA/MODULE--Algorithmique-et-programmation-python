patient = ("P001", "Ahmed", 25, 1.75, 70.5)
Key = ("Id","nome","age","taille","poids")
print(f"{Key[0]}: {patient[0]}")
print(f"{Key[1]}: {patient[1]}")
print(f"{Key[2]}: {patient[2]}")
print(f"{Key[3]}: {patient[3]}")
print(f"{Key[4]}: {patient[4]}")
print(len(patient))
if "Ahmed" in patient:
	print("Le nom Ahmed existe dans le tuple.")
else:
	print("Le nom Ahmed n'existe pas dans le tuple.")

#les tuples sont immuables, donc on ne peut pas modifier les éléments d'un tuple après sa création. Cependant, on peut créer un nouveau tuple en combinant des éléments existants ou en ajoutant de nouveaux éléments.
