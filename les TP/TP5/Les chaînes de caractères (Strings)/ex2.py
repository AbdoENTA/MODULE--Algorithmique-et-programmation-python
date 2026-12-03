rapport = """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal"""
print(rapport)
print(len(rapport))
print(rapport.count("ECG"))
if rapport.find("Normal")!=-1 :
    print("oui le mot Normal se trouve dans le rapport")
else:
    print("aucun mot 'Normal' se trouve dans le rapport")
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(nouveau_rapport)
lignes_rapport = rapport.splitlines()
print(lignes_rapport)


