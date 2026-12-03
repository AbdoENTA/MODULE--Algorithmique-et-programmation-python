a=input("saisir une phrase relative au domaine biomédical:")
print(a.upper())
print(a.lower())
print(len(a))
print(a.split())
s=0
for i in a.lower() :
    if i in "euio":
        s+=1
print("le nombre de voyelles sont",s)

for mot in a.split():
    print(mot)
print(max(a.split(), key=len))

