from gestionnaire import GestionnaireTaches

gestionnaire = GestionnaireTaches()
gestionnaire.charger_taches()


def afficher_aide():
    print("""
Commandes disponibles :

add <titre>
list
done <index>
delete <index>
priority <index> <haute/moyenne/basse>
desc <index> <description>
date <index> <date d'écheance>
exit
""")


while True:

    commande = input(">>> ").strip()

    if not commande:
        continue

    morceaux = commande.split()
    print(morceaux)
    action = morceaux[0].lower()

    arguments = morceaux[1:]
    print(arguments)
    print(" ".join(arguments[1:]))
    # ===== AJOUT =====

    if action == "add":

        if not arguments:
            print("Titre manquant.")
            continue

        titre = " ".join(arguments)

        gestionnaire.ajouter_tache(titre)

        print(f"Tâche ajoutée : {titre}")

    # ===== LISTE =====

    elif action == "list":

        gestionnaire.afficher_taches()

    # ===== TERMINER =====

    elif action == "done":

        if not arguments:
            print("Index manquant.")
            continue

        try:
            index = int(arguments[0]) - 1

            tache = gestionnaire.marquer_tache_terminee(index)

            if tache:
                print(f"Tâche terminée : {tache.titre}")
            else:
                print("Index invalide.")

        except ValueError:
            print("Index invalide.")

    # ===== SUPPRIMER =====

    elif action == "delete":

        if not arguments:
            print("Index manquant.")
            continue

        try:
            index = int(arguments[0]) - 1

            tache = gestionnaire.supprimer_tache(index)

            if tache:
                print(f"Tâche supprimée : {tache.titre}")
            else:
                print("Index invalide.")

        except ValueError:
            print("Index invalide.")

    # ===== PRIORITÉ =====

    elif action == "priority":

        if len(arguments) < 2:
            print("Usage : priority <index> <haute/moyenne/basse>")
            continue

        try:
            index = int(arguments[0]) - 1

            priorite = arguments[1].capitalize()

            tache = gestionnaire.marquer_tache_priorite(index, priorite)

            if tache:
                print(f"Priorité mise à jour : {tache.titre}")
            else:
                print("Index invalide.")

        except ValueError:
            print("Index invalide.")

    # ===== DESCRIPTION =====

    elif action == "desc":

        if len(arguments) < 2:
            print("Usage : desc <index> <description>")
            continue

        try:
            index = int(arguments[0]) - 1

            description = " ".join(arguments[1:])

            tache = gestionnaire.marquer_tache_description(index, description)

            if tache:
                print(f"Description mise à jour : {tache.titre}")
            else:
                print("Index invalide.")

        except ValueError:
            print("Index invalide.")

    # ===== DATE =====
    elif action == "date":
        if len(arguments) < 2:
            print("Usage : date <index> <date d'échéance>")
            continue
        try:
            index = int(arguments[0]) - 1
            
            date = " ".join(arguments[1:])
            
            tache = gestionnaire.marquer_tache_date_echeance(index,date)

            if tache:
                print(f"Date d'échéance mise à jour : {tache.titre}")
            else:
                print("Index invalide")
        except ValueError:
            print("Index invalide")


    # ===== AIDE =====

    elif action == "help":

        afficher_aide()

    # ===== SORTIE =====

    elif action == "exit":

        print("Au revoir !")
        break

    else:

        print("Commande inconnue.")