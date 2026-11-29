patient_A = [36.8, 37.2, 37.0, 36.9] 
patient_B = [37.1, 38.0, 37.5, 37.3]
Fusion=patient_A+patient_B
s=0
for i in range(len(Fusion)):
    s+=Fusion[i]
s=s/len(Fusion)
print(f"la moyenne est : {s:.2f}")
max=max(Fusion)
min=min(Fusion)
print(f" la valeur maximal est : {max} \n la valeur minimal est : {min}")
for i in range(len(Fusion)):
    if Fusion[i]>37.5:
        print(f"la valeur {Fusion[i]} est superieur a 37.5")
g=sorted(Fusion)
print(f"les valeurs triees sont : {g}")
