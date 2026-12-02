constantes = {"temperature": 37.2,
              "frequence_cardiaque": 78,
              "frequence_respiratoire": 16,
              "saturation_oxygene": 98}
print(constantes)
print("la temperature ",constantes.get("temperature"))
constantes["frequence_respiratoire"]=82
constantes["pression_arterielle"]= None
print(constantes.items())
k=[s for s in constantes.values() if type(s) in (int,float)]
print(k)
m=sum(k)/len(constantes)
print("le moyenne ",m)
l=list(constantes.keys())
print(l)
