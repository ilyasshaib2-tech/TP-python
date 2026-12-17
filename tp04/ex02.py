x=int(input("Enter a number: "))
for i in range(1,x+1):
    p=1
    for j in range(1,x+1):
        p=i*j
        print(p,end="\t")
    print()