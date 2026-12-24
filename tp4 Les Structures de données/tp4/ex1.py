# Exercice 1 : Fiche d'un patient
patient = {"id": "P001", "nom": "Ahmed", "age": 25, "taille": 1.75,
           "poids": 70.5, "groupe_sanguin": "O+"}
print("1. Dictionnaire complet :", patient)
print("2. Nom :", patient["nom"])
print("3. Âge :", patient["age"])
print("4. Groupe sanguin :", patient["groupe_sanguin"])
patient["poids"] = 72.0
print("5. Après modification du poids :", patient)
patient["sexe"] = "M"
print("6. Après ajout de la clé sexe :", patient)
del patient["taille"]
print("7. Après suppression de la clé taille :", patient)
print("8. Clés :", list(patient.keys()))
print("9. Valeurs :", list(patient.values()))
print("10. Parcours avec une boucle for :")
for cle, valeur in patient.items():
    print("   ", cle, ":", valeur)
