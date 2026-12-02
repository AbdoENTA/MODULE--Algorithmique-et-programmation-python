patients = {    "P001": {        "nom": "Ahmed",        "age": 25,        "temperature": 37.1    },
                "P002": {        "nom": "Sara",        "age": 30,        "temperature": 36.8    },
                "P003": {        "nom": "Youssef",        "age": 40,        "temperature": 37.5    },
            }
print(patients)
print(patients["P002"]["nom"])
print(patients["P003"]["temperature"])
patients["P004"]={}
patients["P001"]["age"]=20
print(patients)
s=0
l=0
t=[]
for j , i in patients.items() :
    if type(i.get("temperature")) in (int,float):
        s+=i.get("temperature")
        l+=1
        if i.get("temperature") > 37.0 :
            t.append(j)


m=s/l
print(f"le moyenne de temperature pour tous les patients est {m:.2f}")
print("les patients dont la température enregistrée est supérieure à 37.0 sont", end=" ")
print(t)
print(len(patients))


