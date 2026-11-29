a = input("Entrez une chaîne : ")
b = input("Entrez un caractère : ")
s=0
for i in a:
    if i == b:
        s += 1 
print("Nombre d'occurrences :", s)