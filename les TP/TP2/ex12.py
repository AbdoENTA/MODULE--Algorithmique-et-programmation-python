print("resolution d'une equation de 2eme degree s'ecrit sous la forme de ax²+bx+c=0")
a=float(input("la valeur de a="))
b=float(input("la valeur de b="))
c=float(input("la valeur de c="))
if a==0 and b==0 and c==0 :
    print("la solution de equation est l'ensemble R")
else :
    if a==0 and b==0 :
        print("la solution de cette equation n'est pas defini")
if a==0 :
    print(f"==> ({b})x=-({c})")
    x=(-c)/(b)
    print(f"==> x=-({c})/({b})")
    print(f"alors la solution de l'equation est x={x:.2f}")
else :
    Δ=(b*b)-(4*a*c)
    print(f"on calcule Δ=({b})²-4*({a})*({c}) ==> Δ={Δ}")
    if Δ==0 :
        x=(-b)/(2*a)
        print(f"la solution de cette equation est x={x:.2f}")
    if Δ>0 :
        print("on a Δ>0 ; l'equation admet deux solution dans R")
        x1=(-b-Δ**0.5)/(2*a)
        x2=(-b+Δ**0.5)/(2*a)
        print(f"x1={x1:.2f} et x2={x2:.2f}")
    else :
        print("on a Δ<0 ; l'equation admet deux solution dans C")
        rel=-b/(2*a)
        k=-Δ
        k=k**0.5
        img=k/2*a
        x1=complex(rel , img)
        x2=complex(rel , -img)
        print(f"les solutions sont x1={x1:.2f} et x2={x2:.2f}")



