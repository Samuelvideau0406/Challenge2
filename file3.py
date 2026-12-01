
import os
import csv

# creation du fichier texte
FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "taches.txt")


liste = [
    {"id": 1, "tache": "je suis samuel", "terminee": False},
    {"id": 2, "tache": "j'ai 10 ans", "terminee": False},
    {"id": 3, "tache": "j'aime le foot", "terminee": False}
]


def sauvegarder(x):
    """Enregistre les tâches dans le fichier texte taches.txt."""
    try:
        with open(FICHIER, "w", encoding="utf-8", newline="") as fichier:
            ecrivain = csv.writer(fichier, delimiter=";")
            ecrivain.writerow(["id", "tache", "terminee"])
            for element in x:
                ecrivain.writerow([
                    element["id"], element["tache"], element["terminee"]
                ])
    except OSError as erreur:
        print(f"Erreur pendant la sauvegarde : {erreur}")


def charger():
    """Charge les tâches depuis taches.txt."""
    if not os.path.exists(FICHIER):
        sauvegarder(liste)
        return [element.copy() for element in liste]

    taches = []
    try:
        with open(FICHIER, "r", encoding="utf-8", newline="") as fichier:
            lecteur = csv.DictReader(fichier, delimiter=";")
            for ligne in lecteur:
                taches.append({
                    "id": int(ligne["id"]),
                    "tache": ligne["tache"],
                    "terminee": ligne["terminee"].strip().lower() == "true"
                })
        return taches
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as erreur:
        print(f"Impossible de lire le fichier : {erreur}")
        print("Les tâches de départ vont être rechargées.")
        sauvegarder(liste)
        return [element.copy() for element in liste]


def afficher(x):
    """Affiche toutes les tâches avec leur identifiant et leur statut."""
    if len(x) == 0:
        print("\nCette liste est vide.")
        return

    print("\n========== LISTE DES TÂCHES ==========")
    for element in x:
        statut = "Terminée" if element["terminee"] else "À faire"
        print(f'{element["id"]}. {element["tache"]} [{statut}]')
    print("======================================")


def ajouter(tache, x):
    """Ajoute une tâche si elle n'est ni vide ni déjà présente."""
    tache = tache.strip()

    if len(tache) == 0:
        return "Erreur : vous devez saisir une tâche."

    for element in x:
        if element["tache"].strip().casefold() == tache.casefold():
            return "Cette tâche a déjà été saisie."

    nouvel_id = max((element["id"] for element in x), default=0) + 1
    x.append({
        "id": nouvel_id,
        "tache": tache,
        "terminee": False
    })
    sauvegarder(x)
    return "Tâche ajoutée avec succès."


def supprimer(x):
    """Supprime une tâche à partir de son identifiant."""
    if len(x) == 0:
        print("Cette liste est vide. Aucune tâche à supprimer.")
        return

    afficher(x)
    try:
        identifiant = int(input("Identifiant de la tâche à supprimer : "))
    except ValueError:
        print("Erreur : veuillez saisir un nombre entier.")
        return

    for element in x:
        if element["id"] == identifiant:
            x.remove(element)
            sauvegarder(x)
            print("Tâche supprimée avec succès.")
            return

    print("Aucune tâche ne possède cet identifiant.")


def terminer(x):
    """Marque une tâche comme terminée à partir de son identifiant."""
    if len(x) == 0:
        print("Cette liste est vide. Aucune tâche à modifier.")
        return

    afficher(x)
    try:
        identifiant = int(input("Identifiant de la tâche à terminer : "))
    except ValueError:
        print("Erreur : veuillez saisir un nombre entier.")
        return

    for element in x:
        if element["id"] == identifiant:
            if element["terminee"]:
                print("Cette tâche est déjà terminée.")
            else:
                element["terminee"] = True
                sauvegarder(x)
                print("La tâche a été marquée comme terminée.")
            return

    print("Aucune tâche ne possède cet identifiant.")


def filtrer(x):
    """Affiche les tâches selon leur statut."""
    print("\n1. Toutes les tâches")
    print("2. Tâches à faire")
    print("3. Tâches terminées")
    choix = input("Votre choix : ").strip()

    if choix == "1":
        resultat = x
    elif choix == "2":
        resultat = [element for element in x if not element["terminee"]]
    elif choix == "3":
        resultat = [element for element in x if element["terminee"]]
    else:
        print("Choix invalide.")
        return

    afficher(resultat)


def menu():
    """Affiche le menu principal."""
    print("\n========== GESTIONNAIRE DE TÂCHES ==========")
    print("1. Afficher les tâches")
    print("2. Ajouter une tâche")
    print("3. Supprimer une tâche")
    print("4. Marquer une tâche comme terminée")
    print("5. Filtrer les tâches par statut")
    print("0. Quitter")
    print("============================================")


def main():
    """Fonction principale du programme."""
    taches = charger()
    print("Bienvenue dans votre gestionnaire de tâches !")

    while True:
        menu()
        choix = input("Choisissez une option : ").strip()

        if choix == "1":
            afficher(taches)
        elif choix == "2":
            nouvelle_tache = input("Entrez la nouvelle tâche : ")
            print(ajouter(nouvelle_tache, taches))
        elif choix == "3":
            supprimer(taches)
        elif choix == "4":
            terminer(taches)
        elif choix == "5":
            filtrer(taches)
            print("m te kontan wè w al fè wout")
        elif choix == "0":
            sauvegarder(taches)
            break
        else:
            print("Choix invalide. Veuillez choisir une option du menu.")


if __name__ == "__main__":
    main()
