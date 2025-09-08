import json
from datetime import datetime
from config import setting

class BaseModel:
    
    def __init__(self, id):
        self.id = id or self._generate_id()
        self.created_at = datetime.now().isoformat()
        self.updated_at = self.created_at
     
    # Generer un ID avec un timestamp en millisecondes   
    def _generate_id(self):
        return int(datetime.now().timestamp() * 1000)
    
    # Convertir un objet en un dictionnaire en le copiant
    def to_dict(self):
        return self.__dict__.copy()
    
    def __str__(self):
        return f"{self.__class__.__name__}(id={self.id})"