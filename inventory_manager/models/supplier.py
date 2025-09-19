from models.base_model import BaseModel
from datetime import datetime
from utils.validators import validate_supplier


class Supplier(BaseModel):
    def __init__(self, id, name, email=None, phone=None,  contact_person=None, address=None, created_at=None):
        self.id = id or self.generate_id()
        self.name = name
        self.email = email
        self.phone = phone
        self.contact_person = contact_person
        self.address = address
        self.created_at = created_at or datetime.now().strftime('%d/%m/%Y à %H:%M:%S')
        

    # Valider les donnees du produit
    def validate(self):
        return validate_supplier(self.name, self.email, self.phone)

    
    def __str__(self):
        return f" - id : {self.id}\n - nom : {self.name}\n - email : {self.email}\n - phone : {self.phone}\n"
        