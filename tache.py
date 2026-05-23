class Tache:

    def __init__(self, titre, terminee=False, priorite="Moyenne", date_echeance=None, description=""): # constructeur, appelé lors de la création d'une nouvelle tâche. self est l'objet lui-même, titre est variable attachée à l'objet chaque tâche possède son propre titre. 
        self.titre = titre
        self.terminee = terminee
        self.priorite = priorite
        self.date_echeance = date_echeance
        self.description = description

    def marquer_terminee(self):
        self.terminee = True

    def afficher(self):
        statut = "✅" if self.terminee else "❌"
        texte = f"{statut} {self.titre}"
        
        if self.priorite:
            texte += f" - Priorité: {self.priorite}"
        
        if self.date_echeance:
            texte += f" - Échéance: {self.date_echeance}"
        
        if self.description:
            texte += f" - Description: {self.description}"

        return texte
        
    def modifier_priorite(self, priorite=None):
        self.priorite = priorite

    def modifier_date_echeance(self, date=None):
        self.date_echeance = date

    def modifier_description(self, description = ""):
        self.description = description.strip()

    # convertir objet en dictionnaire
    def to_dict(self):
        return {
            "titre": self.titre, 
            "terminee": self.terminee,
            "priorite": self.priorite,
            "date_echeance": self.date_echeance,
            "description": self.description
        }
    
    # convertir dictionnaire en objet
    @classmethod
    def from_dict(cls, data):
        return cls(
            titre = data["titre"], 
            terminee = data["terminee"],
            priorite = data.get("priorite", "Moyenne"),
            date_echeance = data.get("date_echeance", None),
            description = data.get("description", "")
        )
    