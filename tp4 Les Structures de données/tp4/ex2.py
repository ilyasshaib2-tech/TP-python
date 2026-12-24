# Exercice 2 : Gestion des équipements
equipements = {"ECG001": "Fonctionnel", "IRM001": "En maintenance",
               "SCN001": "Fonctionnel", "ECH001": "Hors service"}
print("1. Tous les équipements :", equipements)
print("2. État de IRM001 :", equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
print("3. Après ajout de DEF001 :", equipements)
equipements["ECH001"] = "En maintenance"
print("4. Après modification de ECH001 :", equipements)
del equipements["SCN001"]
print("5. Après suppression de SCN001 :", equipements)
print("6. Équipements fonctionnels :")
nb_fonctionnels = 0
for code, etat in equipements.items():
    if etat == "Fonctionnel":
        print("   ", code)
        nb_fonctionnels += 1
print("7. Nombre total d'équipements :", len(equipements))
print("8. Nombre d'équipements fonctionnels :", nb_fonctionnels)
