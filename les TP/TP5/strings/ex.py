a=str(input("Enter a  sentence: "))
v="aeuio"
s=0
for c in a.lower():
    if c in v:
        s+=1
print("The number of vowels in the sentence is:",s)
