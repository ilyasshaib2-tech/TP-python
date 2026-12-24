#Exercice 2 : Décomposition des données
resultat = ("ECG001", "Patient A", 78, "Normal")
id_ecg, nom_patient, frequence, statut = resultat
print(" Variables :")
print("   id_ecg      =", id_ecg)
print("   nom_patient =", nom_patient)
print("   frequence   =", frequence)
print("   statut      =", statut)
id_ecg, nom_patient = nom_patient, id_ecg
print("Après échange -> id_ecg =", id_ecg, "| nom_patient =", nom_patient)
nouveau = (resultat[0], resultat[2], resultat[3])
print("Nouveau tuple :", nouveau)