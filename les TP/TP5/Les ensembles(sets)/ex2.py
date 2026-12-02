ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"] 
ID1=set(ID)
print("Les identifiants uniques sont:", ID1)
print(len(ID1),"les element de l'ensemble")
print(len(ID),"les element de la liste")
"""
les element de la liste superieur a l'ensemble 
parce que la liste contient des doublons et l'ensemble ne contient que des elements uniques
"""
P=[]

for i in ID1:
    n=ID.count(i)
    if n>1:
        P.append(i)
print("Les identifiants en double sont:", P)
