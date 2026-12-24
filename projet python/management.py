from data import artifacts


def add_artifact(artifact):
    for artifact in artifacts:
        if artifact["inventory_id"] == artifact["inventory_id"]:
            print("Erreur : ce numéro d'inventaire existe déjà.")
            return
    value = artifact["estimated_value"]
    if type(value) not in (int, float) or value < 0:
        print("Erreur : la valeur estimée doit être un nombre positif ou nul.")
        return
    artifacts.append(artifact)
    print("La pièce a été ajoutée.")



def delete_artifact(inventory_id):
    for artifact in artifacts:
        if artifact["inventory_id"] == inventory_id:
            artifacts.remove(artifact)
            print("La pièce a été supprimée.")
            return
    print("Erreur : cette pièce n'existe pas.")


def update_estimated_value(inventory_id, value):
    for artifact in artifacts:
        if artifact["inventory_id"] == inventory_id:
            if type(value) not in (int, float) or value < 0:
                print("Erreur : la valeur estimée doit être un nombre positif ou nul.")
                return
            a["estimated_value"] = value
            print("La valeur estimée a été mise à jour.")
            return
    print("Erreur : cette pièce n'existe pas.")
