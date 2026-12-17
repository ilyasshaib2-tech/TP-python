x = input("enter une chaine: ")
s = x[0]
i = 1
while i < len(x):
    if x[i] != s[-1]:
        s += x[i]
    i += 1
print(s)