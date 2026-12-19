
# Saisie du nombre de nucléotides
A = int(input("Nombre de bases A : "))
T = int(input("Nombre de bases T : "))
G = int(input("Nombre de bases G : "))
C = int(input("Nombre de bases C : "))

# Calcul de la masse molaire totale
Masse = (A * 313) + (T * 304) + (G * 329) + (C * 289)

# Affichage du résultat
print("La masse molaire totale est :", Masse, "g/mol")

