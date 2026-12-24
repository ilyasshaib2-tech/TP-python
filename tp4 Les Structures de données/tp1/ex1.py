#TP 1 : Les listes 
# Exercice 1 : Gestion des températures 
temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print("1. Liste des températures :", temperatures)
print("2. Première :", temperatures[0], "| Dernière :", temperatures[-1])
print("3. Température à la 3ème heure :", temperatures[2])
temperatures.append(37.2)
print("4. Après ajout de 37.2 :", temperatures)
temperatures[1] = 37.0
print("5. Après modification de la 2ème température :", temperatures)
temperatures.remove(38.2)
print("6. Après suppression de 38.2 :", temperatures)
print("7. Nombre de températures :", len(temperatures))
moyenne = sum(temperatures) / len(temperatures)
print("8. Température moyenne :", round(moyenne, 2))
print("9. Maximale :", max(temperatures), "| Minimale :", min(temperatures))
print("10. Températures > 37.5 :")
for t in temperatures:
    if t > 37.5:
        print("   ", t)