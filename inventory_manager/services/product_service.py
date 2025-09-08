import json
import datetime
from models.product import Product

from config.settings import INVENTORY_FILE_PATH
class Product_Service(Product):
    def __init__(self, filename=INVENTORY_FILE_PATH ):
        self.product = Product().__str__()
        self.filename = filename
    
    def add_product(self):
        print("Produit")
        print(self.product)
        # exists_data = {}
        # try:
        #     with open(INVENTORY_FILE_PATH, 'r', encoding='utf-8') as file:
        #         exists_data = json.load(file)
        #     if self.name not in exists_data['products']:
        #         exists_data['products'][self.name] = {
        #             "id" : id,
        #             "description" : self.description,
        #             "category_id" : self.category_id,
        #             "supplier_id" : self.supplier_id,
        #             "price" : self.price,
        #             "cost" : self.cost,
        #             "quantity" : self.quantity,
        #             "min_quantity" : self.min_quantity,
        #             "sku" : self.sku,
        #             "created_at" : self.created_at,
        #             "updated_at" : self.updated_at
        #         }
        #         print(exists_data['products'])
        #     else:
        #         print(f"Le produit {self.name} existe déjà !")
        # except Exception as e:
        #     print("Erreur lors de l'ajout du produit : ", e)
        
    