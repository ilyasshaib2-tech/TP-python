service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}

print("Service A :", sorted(service_A))
print("Service B :", sorted(service_B))
print("Suivis par les deux :", sorted(service_A.intersection(service_B)))
print("Uniquement A :", sorted(service_A.difference(service_B)))
print("Uniquement B :", sorted(service_B.difference(service_A)))
tous = service_A.union(service_B)
print("Au moins un service :", sorted(tous))
print("Nombre total de patients distincts :", len(tous))