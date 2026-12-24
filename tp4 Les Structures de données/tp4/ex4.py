# Exercice 4 : Gestion de plusieurs patients
patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5},
}
print("1. Informations de tous les patients :")
for code, infos in patients.items():
    print("   ", code, ":", infos)
print("2. Nom de P002 :", patients["P002"]["nom"])
print("3. Température de P003 :", patients["P003"]["temperature"])
patients["P004"] = {"nom": "Fatima", "age": 28, "temperature": 36.9}
print("4. Après ajout de P004 :", patients["P004"])
patients["P001"]["age"] = 26
print("5. Nouvel âge de P001 :", patients["P001"]["age"])
somme = 0
for infos in patients.values():
    somme += infos["temperature"]
print("6. Température moyenne :", round(somme / len(patients), 2))
print("7. Patients avec température > 37.0 :")
for code, infos in patients.items():
    if infos["temperature"] > 37.0:
        print("   ", code, "-", infos["nom"], ":", infos["temperature"])
print("8. Nombre total de patients :", len(patients))
