from data import artifacts


def search_artifact(inventory_id):
    for artifact in artifacts:
        if artifact["inventory_id"] == inventory_id:
            print("Inventory ID    :", artifact["inventory_id"])
            print("Title           :", artifact["title"])
            print("Creator         :", artifact["creator"])
            print("Period          :", artifact["period"])
            print("Category        :", artifact["category"])
            print("Estimated value :", artifact["estimated_value"])
            return
    print("Erreur : cette pièce n'existe pas.")


def display_most_valuable():
    if len(artifacts) == 0:
        print("Le catalogue est vide.")
        return
    s = artifacts[0]
    for artifact in artifacts:
        if artifact["estimated_value"] > s["estimated_value"]:
            s = artifact
    print("Pièce la plus valorisée :", s["title"], "-", s["creator"], "-", s["estimated_value"])


def display_artifacts():
    if len(artifacts) == 0:
        print("Le catalogue est vide.")
        return
    for artifact in artifacts:
        print("Inventory ID    :", artifact["inventory_id"])
        print("Title           :", artifact["title"])
        print("Creator         :", artifact["creator"])
        print("Period          :", artifact["period"])
        print("Category        :", artifact["category"])
        print("Estimated value :", artifact["estimated_value"])
        print("-"*40)


def display_top_period():
    if len(artifacts) == 0:
        print("Le catalogue est vide.")
        return
    counts = {}
    for artifact in artifacts:
        counts[artifact["period"]] = counts.get(artifact["period"], 0) + 1
    top = max(counts, key=counts.get)
    print("Période la plus représentée :", top, "(", counts[top], "pièces )")
