from tache import Tache
import json as js

class GestionnaireTaches:

    def __init__(self):
        self.taches = [] # constructeur, appelé lors de la création d'une nouvelle instance de GestionnaireTaches. self est l'objet lui-même, taches est une liste qui stocke les tâches du gestionnaire. Chaque instance de GestionnaireTaches aura sa propre liste de tâches.
        #print("NOUVEAU Gestionnaire créé")
    
    def sauvegarder_taches(self):
        with open("taches.json", "w", encoding = "utf-8") as fichier:
            js.dump(
                [tache.to_dict() for tache in self.taches], 
                fichier, 
                ensure_ascii = False, 
                indent = 4
            ) # la méthode dump() de la bibliothèque json est utilisée pour écrire les données dans un fichier JSON. [tache.to_dict() for tache in self.taches] est une liste de dictionnaires qui représente les tâches du gestionnaire. Chaque tâche est convertie en un dictionnaire en utilisant la méthode to_dict(), qui contient les attributs de l'objet Tache. Cela permet de sauvegarder les tâches dans un format JSON lisible.

    def charger_taches(self): # seulement charger les taches du fichier JSON et de les mettre dans l'instance de GestionnaireTaches qui est une liste des taches, pas de creation d'une nouvelle instance de la classe Tache, ni de marquage de tache comme terminee.

        try:
            with open("taches.json", "r", encoding="utf-8") as fichier:

                taches_data = js.load(fichier) # la méthode load() de la bibliothèque json est utilisée pour lire les données à partir d'un fichier JSON. taches_data est une liste de dictionnaires qui représente les tâches du gestionnaire, chargées à partir du fichier JSON.
                
                self.taches = [
                    Tache.from_dict(tache_data)  # la méthode from_dict() de la classe Tache est utilisée pour créer une instance de Tache à partir d'un dictionnaire tache_data. Cette méthode prend un dictionnaire en entrée et retourne une instance de Tache avec les attributs correspondants. La liste des tâches du gestionnaire est ensuite remplie avec ces instances de Tache créées à partir des données chargées du fichier JSON.
                    for tache_data in taches_data
                ]  # pas besoin de connaitre la structure interne de la classe Tache, ni de faire une boucle for pour créer une instance de la classe Tache pour chaque tâche chargée à partir du fichier JSON. La méthode from_dict() de la classe Tache est utilisée pour créer une instance de Tache à partir d'un dictionnaire, ce qui simplifie le processus de chargement des tâches et rend le code plus propre et plus facile à maintenir.
        except FileNotFoundError:

            self.taches = [] # Si le fichier n'existe pas, on initialise une liste vide pour les tâches.

    def ajouter_tache(self, titre):

        titres = titre.strip().lower()

        for titre in titres.split(","): 

            nouvelle_tache = Tache(titre) # objet de la classe Tache, avec le titre donné en argument. Chaque tâche a un titre et un statut (terminée ou non).
            
            self.taches.append(nouvelle_tache)

            self.sauvegarder_taches()

    def afficher_taches(self):

        if not self.taches:

            print("Aucune tâche dans la liste.")

        else:

            for i, tache in enumerate(self.taches, start=1):

                print(f"{i}. {tache.afficher()}")


    def supprimer_tache(self, index):

        if 0 <= index < len(self.taches):
            
            tache_supprimee = self.taches.pop(index) # tache_supprimee est l'objet de la classe Tache qui a été supprimé de la liste des tâches. La méthode pop() est utilisée pour supprimer la tâche à l'index spécifié et retourner l'objet de la tâche supprimée.
            
            self.sauvegarder_taches() 

            return tache_supprimee # retourner l'objet de la tâche supprimée, ce qui peut être utile pour afficher un message de confirmation ou pour d'autres opérations après la suppression de la tâche.

        return None
    
    def marquer_tache_terminee(self, index):

        if 0 <= index < len(self.taches):
            
            self.taches[index].marquer_terminee() #  appel de la méthode marquer_terminee() de la classe Tache pour marquer la tâche comme terminée.
            
            self.sauvegarder_taches()

            return self.taches[index]
        
        return None
    
    def marquer_tache_priorite(self, index, priorite):

        if 0 <= index < len(self.taches):

            self.taches[index].modifier_priorite(priorite)

            self.sauvegarder_taches()

            return self.taches[index]
        
        return None
    

    def marquer_tache_date_echeance(self, index, date_echeance):

        if 0 <= index < len(self.taches):

            self.taches[index].modifier_date_echeance(date_echeance)

            self.sauvegarder_taches()

            return self.taches[index]
        
        return None

    def marquer_tache_description(self, index, description):

        if 0 <= index < len(self.taches):

            self.taches[index].modifier_description(description)

            self.sauvegarder_taches()

            return self.taches[index]

        return None