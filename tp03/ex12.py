N=int(input("entrer un nombre : "))

for i in range(2,N+1):
    s=0
    for j in range(1,i+1):
        if i%j==0:
            s+=1
    if s==2:
     print(i,"est un nombre premier")

