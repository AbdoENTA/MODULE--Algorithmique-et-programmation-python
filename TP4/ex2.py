a=int(input("saisir la table de multiplication tu veut dire : "))
for i in range (1, a+1):
    for j in range(1, a+1):
        print(f"{i:2d} X {j:2d} = {i*j:2d}",end="\t")
    print(end=3*"\n")
    