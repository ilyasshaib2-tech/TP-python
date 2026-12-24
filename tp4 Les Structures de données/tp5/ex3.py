# Exercice 3 : Analyse d'un texte
phrase = input("Saisir une phrase biomédicale : ")
if phrase.strip() == "":
    print("Aucune phrase saisie.")
else:
    print("1. Majuscules :", phrase.upper())
    print("2. Minuscules :", phrase.lower())
    print("3. Nombre de caractères :", len(phrase))
    mots = phrase.split()
    print("4. Nombre de mots :", len(mots))
    voyelles = "aeiouyàâäéèêëîïôöùûüÿ"
    nb_voyelles = 0
    for c in phrase.lower():
        if c in voyelles:
            nb_voyelles += 1
    print("5. Nombre de voyelles :", nb_voyelles)
    print("6. Mots séparés :")
    for m in mots:
        print("   ", m)
    mots_propres = [m.strip(".,;:!?()\"'") for m in mots]
    print("7. Mot le plus long :", max(mots_propres, key=len))
