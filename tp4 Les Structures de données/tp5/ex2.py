# Exercice 2 : Analyse d'un compte rendu
rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
print("1. Rapport complet :")
print(rapport)
print("2. Nombre de caractères :", len(rapport))
print("3. Nombre de fois où 'ECG' apparaît :", rapport.count("ECG"))
print("4. Contient 'Normal' ?", "Normal" in rapport)
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print("5. Nouvelle chaîne :")
print(nouveau_rapport)
print("6. Lignes (splitlines) :", rapport.splitlines())
