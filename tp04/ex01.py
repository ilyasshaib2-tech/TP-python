x=int(input("Enter a number: "))
s=0
for i in range(1,x):
 if x%i==0:
        s+=i
if s==x:
    print(x,"est un nombre parfait")
else:
    print(x,"n'est pas un nombre parfait")