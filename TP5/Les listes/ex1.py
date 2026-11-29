T = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print("temperature mesurée:", T)
print( T[0] , T[-1])
print(T[2])
T= T+[37.2]
T[1]= 37.0
T.remove(38.2)
s=0
for i in range(len(T)):
    s+=T[i] 
s= s/len(T)
print(f"moyenne: {s:.2f}")
m= T[0]
M= T[0]
for j in range(len(T)):
    if T[j]>M:
        M=T[j]
    if T[j]<m:
        m= T[j]
print (f"max: {M:.2f}")
print (f"min: {m:.2f}")
p=[]
for j in range(len(T)):
    if T[j]>37.5:
        p+=[T[j]]
print(f"température supérieure à 37.5: {p}")

print(T)