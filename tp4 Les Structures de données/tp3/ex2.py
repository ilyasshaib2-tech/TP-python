ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]
ensemble = set(ID)
print("Identifiants uniques :", sorted(ensemble))
print("Nombre d'identifiants uniques :", len(ensemble))
print("Éléments dans la liste :", len(ID), "dans l'ensemble :", len(ensemble))
x = set()
for i in ID:
    if ID.count(i) > 1:
       x.add(i)
print("Identifiants en double :", x)