ch = input("entrer une chaine : ")
resultat = ""
i = 0

while i < len(ch):
    nb = 1
    j = i + 1
    while j < len(ch) and ch[i] == ch[j]:
        nb += 1
        j += 1
    Rt= ch[i] + str(nb)
    resultat += Rt
    i = j
print(resultat)
