#  Exercice 4 : Analyse de plusieurs mesures
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3] 
x=patient_A + patient_B
print("la liste fusionnée des mesures des deux patients est: ",x)
print("la moyenne des mesures des deux patient est: ",round(sum(x)/len(x),2))
print("la valeur max est",max(x))
print("la valeur min est: ",min(x))
for i in x:
    if i>37.5:
        print("les mesures supérieures à 37.5 sont: ",i)
x.sort()
print("Nouvelle liste triée des mesures des deux patients: ",x)
