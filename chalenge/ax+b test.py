print("saisir les valeur de a et b  pour resoluer l'equation de premier degree sous la forme de ax+b=0")
a=float(input("saisir la valeur de a:"))
b=float(input("saisir la valeur de b:"))
print(f"l'equation est : ({a})x+({b})=0")
if a==0 and b==0 :
    print("la solution de l'equation est l'ensemble R")

else :
    if a==0 :
        print("la solution de l'equation n'est pas defini")
    else :
        print(f"==> ({a})x=-({b})")
        x=-b/a
        print(f"==> x=-({b})/({a})")
        print(f"alors la solution de l'equation est x={x:.2f}")
    

 





