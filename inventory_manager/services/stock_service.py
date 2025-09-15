from models.base_model import BaseModel
from services.data_manager import DataManager
from utils.validators import validate_quantity

class StockService(BaseModel):
    def __init__(self):
        self.data_manager = DataManager()
        self.products_data = self.data_manager.get_all('products')


    # Methode pour l'entrée de stock d'un produit
    def add_stock(self, name, quantity):

        product = [product for product in self.products_data if product.get('name') == name] 
        
        if not product:
            return "Produit introuvable"

        validate = validate_quantity(quantity)
        if not validate:
            return "La quantité doit etre superieur ou egal à 0."

        stock = product[0].get('quantity') + quantity
        product[0].update({'quantity' : stock})
        
        success = self.data_manager.update_entity('products', product[0].get('id'), product[0])
        
        if success:
            return True
        else:
            return "Une erreur est survenue lors du sauvegarde dans le fichier"


    # Methode pour la sortie de stock d'un produit
    def soustract_stock(self, name, quantity):
        product = [product for product in self.products_data if product.get('name') == name]

        if not product:
            return "Produit introuvable"

        validate = validate_quantity(quantity)
        if not validate:
            return "La quantité doit etre superieur ou egal à 0."    
        
        if product[0].get('quantity') >= quantity: 
            stock = product[0].get('quantity') - quantity
            product[0].update({'quantity' : stock})
        else:
            return "Quantité insuffisante"

        success = self.data_manager.update_entity('products', product[0].get('id'), product[0])
        
        if success:
            return True
        else:
            return "Une erreur est survenue lors du sauvegarde dans le fichier"


    # Methode pour obtenir les produits en alerte de stock
    def get_low_stock_products(self):
        products = [product for product in self.products_data if product.get('min_quantity') > product.get('quantity')]
        return products

    # Valorisation du stock : Calcul de la valeur totale
    def valorisation_stock(self):
        products = [{'nom' : product.get('name'), 'quantité' : product.get('quantity'), 'prix' : product.get('price'), 'total' : product.get('quantity') * product.get('price')} for product in self.products_data]
        return products
     