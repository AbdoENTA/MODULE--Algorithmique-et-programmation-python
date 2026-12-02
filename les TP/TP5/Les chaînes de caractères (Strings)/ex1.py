identifiant = "  p001-2026  "
identifiant = identifiant.strip()
print(identifiant)
identifiant = identifiant.upper()
identifiant = identifiant.replace("-", "_")
print(identifiant)
print(identifiant.startswith("P001"))
if identifiant.index("2026")>=1 :
    print("la chaine contient 2026")
else :
    print("la chaine ne contient pas 2026")
print(identifiant)


