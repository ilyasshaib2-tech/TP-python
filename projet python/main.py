from data import artifact, artifacts, file_path
from management import add_artifact, delete_artifact, update_estimated_value
from display import (
    search_artifact,
    display_most_valuable,
    display_artifacts,
    display_top_period,
)


def display_menu():
    print()
    print("========== MUSEUM COLLECTION MENU ==========")
    print("1. Ajouter une pièce")
    print("2. Supprimer une pièce")
    print("3. Rechercher une pièce")
    print("4. Afficher la pièce la plus valorisée")
    print("5. Afficher tout le catalogue")
    print("6. Modifier la valeur estimée")
    print("7. Afficher la période la plus représentée")
    print("0. Quitter")
    print("============================================")


def main():
    choice = ""
    while choice != "0":
        display_menu()
        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                new_artifact = {
                    "inventory_id": input("Numéro d'inventaire : ").strip(),
                    "title": input("Titre : ").strip(),
                    "creator": input("Créateur : ").strip(),
                    "period": input("Période : ").strip(),
                    "category": input("Catégorie : ").strip(),
                }
                try:
                    value = float(input("Valeur estimée : "))
                    if value.is_integer():
                        value = int(value)
                    new_artifact["estimated_value"] = value
                    add_artifact(new_artifact)
                except ValueError:
                    print("Erreur : veuillez saisir un nombre.")
            case "2":
                delete_artifact(input("Numéro d'inventaire à supprimer : ").strip())
            case "3":
                search_artifact(input("Numéro d'inventaire à rechercher : ").strip())
            case "4":
                display_most_valuable()
            case "5":
                display_artifacts()
            case "6":
                inventory_id = input("Numéro d'inventaire : ").strip()
                try:
                    value = float(input("Nouvelle valeur estimée : "))
                    if value.is_integer():
                        value = int(value)
                    update_estimated_value(inventory_id, value)
                except ValueError:
                    print("Erreur : veuillez saisir un nombre.")
            case "7":
                display_top_period()
            case "0":
                with open(file_path, "w", encoding="utf-8") as f:
                    for a in artifacts:
                        f.write(a["inventory_id"] + "|" + a["title"] + "|" + a["creator"] + "|"
                                + a["period"] + "|" + a["category"] + "|"
                                + str(a["estimated_value"]) + "\n")
                print("Données sauvegardées. Au revoir !")
            case _:
                print("Choix invalide, réessayez.")


if __name__ == "__main__":
    main()
