a=input("Entrez une chaîne : ")
s=""
for i in a:
    if i== " ":
        s+=""
    else:
        s+=i
b=""
for i in s:
    b+=i.upper()
c=""
for i in b:
    c=i+c
if c==b:
    print("La chaîne est un palindrome")
else: 
    print("La chaîne n'est pas un palindrome")