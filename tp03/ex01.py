N=int(input("entrer un nombre : "))
s=0
for i in range(1,N+1):
   s=s+(1/i)
if N<0:
    print("le nombre doit etre positif")
else:
    print("la somme des N premiers termes de la serie est : ",s)