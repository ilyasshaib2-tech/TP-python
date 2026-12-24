X=input("entrer un nombre : ")
for i in range(1,int(X)+1):
 s=0
 l=str(i)
 for j in l:
     s += int(j) ** len(l)
 if s==i:
   print(i,"est un nombre d'armstrong")
 