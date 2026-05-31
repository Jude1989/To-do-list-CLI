import argparse

from gestionnaire import GestionnaireTaches

gestionnaire = GestionnaireTaches()
gestionnaire.charger_taches()

parser = argparse.ArgumentParser(
    description = "Gestionnaire de tâches CLI"
)

subparsers = parser.add_subparsers(dest="commande")


# ========= ADD ==========

parser_add = subparsers.add_parser(
    "add",
    help="Ajouter une tâche"
    )

parser_add.add_argument("titre")

# ========= LIST =========

subparsers.add_parser(
    "list",
    help="Afficher la liste des tâches"
    )

# ========= DONE ==========

parser_done = subparsers.add_parser(
    "done",
    help="Marquer comme terminée"
    )

parser_done.add_argument("index", type=int)

# ========= SUPPRIMER =========

parser_supprimer = subparsers.add_parser(
    "supprimer",
    help="Supprimer une tâche"
    )

parser_supprimer.add_argument("index", type=int)

# ========== PRIORITE ==========

parse_priorite = subparsers.add_parser(
    "priorite",
    help="Modifier la priorité"
)

parse_priorite.add_argument("index", type=int)
parse_priorite.add_argument(
    "priorite",
    choices=["Haute", "Moyenne", "Basse"]
)

# ========== DATE ===========

parser_date = subparsers.add_parser(
    "date",
    help="Modifier la date d'échéance"
    )

parser_date.add_argument("index", type=int)
parser_date.add_argument("date")

# ========= DESCRIPTION ==========

parser_description = subparsers.add_parser(
    "description",
    help="Modifier la description"
    )

parser_description.add_argument("index",type=int)
parser_description.add_argument("description")

args = parser.parse_args()

# ====== EXECUTION ======

if args.commande == "add":

    gestionnaire.ajouter_tache(args.titre)

    print(f"Tâche ajoutée :  {args.titre}")

elif args.commande == "list":

    gestionnaire.afficher_taches()

elif args.commande == "done":

    tache = gestionnaire.marquer_tache_terminee(args.index - 1)

    if tache:
        print(f"Tâche terminée : {tache.titre}")
    else :
        print("Index invalide.")

elif args.commande == "date":

    tache = gestionnaire.marquer_tache_date_echeance(args.index - 1, args.date)

    if tache:
        print(f"Date d'échéance de la tâche est marquée : {tache.titre}")
    else :
        print("Index invalide")

elif args.commande == "supprimer":

    tache = gestionnaire.supprimer_tache(args.index - 1)

    if tache :
        print(f"Tâche supprimée : {tache.titre}")
    else:
        print("Index invalide")

elif args.commande == "priorite":

    tache = gestionnaire.marquer_tache_priorite(args.index - 1, args.priorite)

    if tache:
        print(f"La priorité de la tâche {tache.titre} a été modifiée")
    else:
        print("Index invalide")
    
elif args.commande == "description":

    tache = gestionnaire.marquer_tache_description(args.index -1, args.description)

    if tache :
        print(f"Tâche marquée avec une description : {tache.titre}")
    else:
        print("Index invalide")