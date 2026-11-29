a=int(input("Enter a number: "))
if a > 0:
    s=0
    for i in range(1, a+1):
        b=1/i
        s += b
    print(s)
else :
    print("Please enter a positive number.")