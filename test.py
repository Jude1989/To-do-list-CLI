# import argparse

# parser = argparse.ArgumentParser()


# parser.add_argument("--priorité", action="store_true")
# parser.add_argument('-c', '--count',action="store_true")  
# parser.add_argument("--action", action="store_true")
# parser.add_argument("titres", nargs="+")
# parser.add_argument("index", type=int, nargs="?")

# args = parser.parse_args()

# print(f"l'objet parser : {parser}")
# print(f"l'objet args : {args}")
# print(f"l'attribut action de l'objet args : {args.action}")
# print(f"l'attribut titre de l'objet args : {args.titres}")
# print(f"l'attribut c de l'objet args : {args.count}")
# print(f"l'attribut priorité de l'objet args : {args.priorité}")
# print(f"l'attribut index de l'objet args : {args.index}")

# # import sys

# # print(sys.argv)
import argparse

parser = argparse.ArgumentParser()



subparsers = parser.add_subparsers(dest="commande")

ajouter_parser = subparsers.add_parser("ajouter")
ajouter_parser.add_argument("titre")

supprimer_parser = subparsers.add_parser("supprimer")
supprimer_parser.add_argument("index", type=int)

args = parser.parse_args()

print(args.commande)
print(args.index)
