from models.base_model import BaseModel
from datetime import datetime

class Category(BaseModel):
    def __init__(self, id, name, description=None, created_at=None):
        self.id = id or self.generate_id()
        self.name = name
        self.description = description
        self.created_at = created_at or datetime.now().strftime('%d/%m/%Y à %H:%M:%S')

    def __str__(self):
        return f" - id : {self.id}\n - nom : {self.name}\n - description : {self.description}\n - date de creation : {self.created_at}\n"