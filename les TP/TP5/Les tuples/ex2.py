appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)

# 1. Comparer les deux tuples
print("Les tuples sont-ils identiques ?", appareil_1 == appareil_2)
print("Comparaison lexicographique :", appareil_1 < appareil_2)

# 2. Créer un tuple contenant toutes les mesures
toutes_les_mesures = appareil_1 + appareil_2
print("Toutes les mesures :", toutes_les_mesures)

# 3. Afficher séparément les mesures de chaque appareil
print("Mesures de l'appareil 1 :", appareil_1)
print("Mesures de l'appareil 2 :", appareil_2)

# 4. Calculer la moyenne des mesures
moyenne_1 = sum(appareil_1) / len(appareil_1)
moyenne_2 = sum(appareil_2) / len(appareil_2)
print("Moyenne de l'appareil 1 :", moyenne_1)
print("Moyenne de l'appareil 2 :", moyenne_2)

# 5. Déterminer l'appareil dont la moyenne est la plus élevée
if moyenne_1 > moyenne_2:
	print("L'appareil 1 possède la moyenne la plus élevée.")
elif moyenne_2 > moyenne_1:
	print("L'appareil 2 possède la moyenne la plus élevée.")
else:
	print("Les deux appareils ont la même moyenne.")
