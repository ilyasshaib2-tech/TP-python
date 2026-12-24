# nombre parfait
# x=int(input("Enter a number: "))
# s=0
# for i in range(1,x):
#  if x%i==0:
#         s+=i
# if s==x:
#     print(x,"est un nombre parfait")
# else:
#     print(x,"n'est pas un nombre parfait")
# les nombres parfaits
N=int(input("entrer un nombre : "))
for i in range(1,N+1):
    s=0
    for j in range(1,i):
        if i%j==0:
            s+=j
    if s==i:
     print("les nombre parfait entre 1 et",N,"sont :",i)