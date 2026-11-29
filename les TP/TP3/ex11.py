a=int(input("saisir un nombre: "))
b=int(input("saisir la forme ; 'T.rectangele (1)' , 'T.rectangle inverse (2)' , 'T.isocel(3)'"))
if b==1 :
    for i in range(1 ,a+1):
        s=0
        s="*"*i
        print(s)
if b==2 :
    for i in range(1,a+1):
        s=0
        s=" "*(a-i)+"*"*i
        print(s)

if b==3:
    for i in range(1,a+1):
        if i==1:
            s=" "*(a)-" "*0.5+"*"*i
            print(s)
        s=" "*(a-i)+2*"*"*i
        print (s)