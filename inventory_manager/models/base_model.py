import json
from datetime import datetime
from config import settings

class BaseModel:
    
    def __init__(self, id, created_at=None, updated_at=None):
        self.id = id or self._generate_id()
        self.created_at = created_at or datetime.now().isoformat()
        self.updated_at = updated_at or self.created_at
     
    # Generer un ID avec un timestamp en millisecondes   
    def _generate_id(self):
        return int(datetime.now().timestamp() * 1000)
    
    # Convertir un objet en un dictionnaire en le copiant
    def to_dict(self):
        return self.__dict__.copy()

    # Methode de sauvegarde a implementer
    def save(self):
        raise NotImplementedError("Erreur : méthode de sauvegarde n'est pas implementée.")

    # Methode de suppression a implementer
    def delete(self):
        raise NotImplementedError("Erreur : méthode de suppression n'est pas implementée.")
    
    def __str__(self):
        return f"{self.__class__.__name__}(id={self.id})"