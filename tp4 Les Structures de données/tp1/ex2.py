# Exercice 2 : Gestion des mesures cardiaques
Fréquences= [72, 75, 80, 78, 85, 90, 76, 82]
c=0
s=0
print("Fréquences :", Fréquences)
Fréquences.append(77)
Fréquences.sort()
print("Fréquences triées (croissantes) :", Fréquences)
Fréquences.sort(reverse=True)
print("Fréquences triées (décroissantes) :", Fréquences)
for i in Fréquences:
 if i==80:
  c+=1
print("la valeur 80 est présente",c,"fois")
for j in Fréquences:
 if j==90:
  s+=1
if s==0:
 print("la valeur 90 n`est pas exist")
else:
 print("la valeur 90 exist")
x=[]
for l in Fréquences:
    if l>80:
     x.append(l)
     print("les valeurs supérieures à 80 sont :",x)
     print("moyenne des fréquences :",round(sum(Fréquences)/len(Fréquences),2))
