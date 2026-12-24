# Exercice 3 : Suivi des constantes vitales
constantes = {"temperature": 37.2, "frequence_cardiaque": 78,
              "frequence_respiratoire": 16, "saturation_oxygene": 98}
print("1. Toutes les constantes :", constantes)
print("2. Température :", constantes["temperature"])
constantes["frequence_cardiaque"] = 82
print("3. Après modification de la fréquence cardiaque :", constantes["frequence_cardiaque"])
# La valeur n'est pas précisée dans l'énoncé : on met une chaîne (non numérique)
constantes["pression_arterielle"] = "120/80"
print("4. Après ajout de pression_arterielle :", constantes)
print("5. Clés et valeurs :")
for cle, valeur in constantes.items():
    print("   ", cle, "=", valeur)
numeriques = []
for v in constantes.values():
    if isinstance(v, (int, float)):
        numeriques.append(v)
print("6. Moyenne des valeurs numériques :", round(sum(numeriques) / len(numeriques), 2))
noms = list(constantes.keys())
print("7. Liste des noms des constantes :", noms)
