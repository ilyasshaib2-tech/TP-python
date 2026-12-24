#  Exercice 3 : Gestion des équipements
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"] 
s=0
print("Équipements :", equip)
equip.append("Défibrillateur")
equip.remove("Scanner")
for i in equip:
    if i=="ECG":
     print("ECG exist dans la list")
    else:
      print("ECG n`est pas exist dans la list")

for j in equip:
   if len(j)>8:
      print("equipement avec plus de 8 caractères :", j)
      for k in equip:
         s=s+1
print("le nombre totale d`equipement est",s)
l=equip.copy()
print("Copie de la liste des équipements :", l)
print("Liste originale :", equip)