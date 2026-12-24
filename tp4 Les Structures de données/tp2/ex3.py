# Exercice 3 : Comparaison des mesures
appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)
if appareil_1<appareil_2:
    print("appareil_1<appareil_2")
elif appareil_1==appareil_2:
    print("appareil_1==appareil_2")
else :
 print("appareil_1>appareil_2")
toutes= appareil_1 + appareil_2
print(" Toutes les mesures :",toutes)
print("Appareil 1 :", appareil_1)
print("  Appareil 2 :", appareil_2)
moy_1 = sum(appareil_1) / len(appareil_1)
moy_2 = sum(appareil_2) / len(appareil_2)
print("Moyenne appareil 1 :", moy_1)
print(" Moyenne appareil 2 :", moy_2)
if moy_1 > moy_2:
    print(" L'appareil 1 a la moyenne la plus élevée")
elif moy_2 > moy_1:
    print(". L'appareil 2 a la moyenne la plus élevée")
else:
    print(" Les deux appareils ont la même moyenne")