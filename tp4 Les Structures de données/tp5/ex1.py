# Exercice 1 : Nettoyage des données
identifiant = " p001-2026 "
print("1. Chaîne initiale :", repr(identifiant))
identifiant = identifiant.strip()
print("2. Après strip() :", repr(identifiant))
identifiant = identifiant.upper()
print("3. En majuscules :", identifiant)
identifiant = identifiant.replace("-", "_")
print("4. Après remplacement du tiret :", identifiant)
print("5. Commence par 'P001' ?", identifiant.startswith("P001"))
print("6. Contient '2026' ?", "2026" in identifiant)
print("7. Résultat final :", identifiant)
