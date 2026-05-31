import argparse

from gestionnaire import GestionnaireTaches

gestionnaire = GestionnaireTaches()
gestionnaire.charger_taches()

parser = argparse.ArgumentParser(
    description = "Gestionnaire de tâches CLI"
)

subparsers = parser.add_subparsers(
    dest="commande",
    required=True
    )


# ========= ADD ==========

parser_add = subparsers.add_parser(
    "add",
    help="Ajouter une tâche"
    )

parser_add.add_argument("titre")

def commande_add(args):
    gestionnaire.ajouter_tache(args.titre)

parser_add.set_defaults(func=commande_add)


# ========= LIST =========

parser_list = subparsers.add_parser(
    "list",
    help="Afficher la liste des tâches"
    )

def commande_list(args):
    gestionnaire.afficher_taches()

parser_list.set_defaults(func=commande_list)

# ========= DONE ==========

parser_done = subparsers.add_parser(
    "done",
    help="Marquer comme terminée"
    )

parser_done.add_argument("index", type=int)


def commande_done(args):
    gestionnaire.marquer_tache_terminee(args.index-1)

parser_done.set_defaults(func=commande_done)


# ========= SUPPRIMER =========

parser_supprimer = subparsers.add_parser(
    "supprimer",
    help="Supprimer une tâche"
    )

parser_supprimer.add_argument("index", type=int)

def commande_supprimer(args):
    gestionnaire.supprimer_tache(args.index-1)

parser_supprimer.set_defaults(func=commande_supprimer)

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

def commande_priorite(args):
    gestionnaire.marquer_tache_priorite(args.index-1, args.priorite)

parse_priorite.set_defaults(func=commande_priorite)


# ========== DATE ===========

parser_date = subparsers.add_parser(
    "date",
    help="Modifier la date d'échéance"
    )

parser_date.add_argument("index", type=int)
parser_date.add_argument("date")

def commande_date(args):
    gestionnaire.marquer_tache_date_echeance(args.index-1, args.date)

parser_date.set_defaults(func=commande_date)

# ========= DESCRIPTION ==========

parser_description = subparsers.add_parser(
    "description",
    help="Modifier la description"
    )

parser_description.add_argument("index",type=int)
parser_description.add_argument("description")

def commande_description(args):
    gestionnaire.marquer_tache_description(args.index-1, args.description)

parser_description.set_defaults(func=commande_description)


args = parser.parse_args()


# ====== EXECUTION ======
args.func(args)
