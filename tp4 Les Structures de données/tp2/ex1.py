# Exercice 1 : Informations d'un patient
patient = ("P001", "Ahmed", 25, 1.75, 70.5)
print("Informations du patient :", patient)
print("l'identifiant du patient: ",patient[0])
print("le nom du patient est: ", patient[1])
print("son age est: ",patient[2])
print("sa taille et ", patient[3], "son poids est: ", patient[4])
for i in patient:
    s=s+1
print("le nombre d'éléments du tuple",s)
for j in patient:
    if j=="Ahmed":
     print("le nom Ahmed existe dans le tuple")
     
print(patient)