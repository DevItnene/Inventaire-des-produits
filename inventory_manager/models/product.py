from models.base_model import BaseModel
from utils.validators import validate_price, validate_cost, validate_quantity, validate_product
from datetime import datetime

class Product(BaseModel):
    def __init__(self, id=None, name='', description='', category_id=None, supplier_id=None, price=0.0, cost=0.0, quantity=0, min_quantity=0, sku='', created_at=None, updated_at=None):
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name = name
        self.description = description
        self.category_id = category_id
        self.supplier_id = supplier_id
        self.price = price
        self.cost = cost
        self.quantity = quantity
        self.min_quantity = min_quantity
        self.sku = sku
    
    # Valider les donnees du produit
    def validate(self):
        return validate_product(self.name, self.price, self.cost, self.quantity)
    
    # Mettre a jour les proprietes du produit
    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
                
        self.updated_at = datetime.now().isoformat()
    
    def __str__(self):
        return f" - id : {self.id}\n - nom : {self.name}\n - prix : {self.price} fcfa\n - stock : {self.quantity}\n - categorie : {self.category_id}\n"
        