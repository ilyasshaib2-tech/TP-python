groupe_A = {"Python", "C", "SQL", "Git"} 
groupe_B = {"Python", "Java", "SQL", "Linux"} 
A=sorted(groupe_A & groupe_B)
print("les compétences communes",A)
print("les compétences propres au groupe A ",groupe_A.difference(groupe_B))
print("les compétences propres au groupe B ",groupe_B.difference(groupe_A))
