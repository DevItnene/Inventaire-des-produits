from models.base_model import BaseModel
from services.data_manager import DataManager
from utils.validators import validate_quantity
from datetime import datetime
from config.settings import HISTORY_FILE_PATH
import json

class StockService(BaseModel):
    def __init__(self):
        self.data_manager = DataManager()
        self.products_data = self.data_manager.get_all('products')
        self.stock_movements = self._load_stock_history()
        
    
    # Methode pour charger les historique du stock 
    def _load_stock_history(self):
        try:
            with open(HISTORY_FILE_PATH, "r", encoding="utf-8") as file:
                return json.load(file)
        except Exception as e:
            print(f"Erreur lors du chargement des données : {e}")
            return {
                    "movements" : []
                }

    def _save_stock_movements(self, new_data):
        data = self.stock_movements
        data['movements'].append(new_data)
        try:
          with open(HISTORY_FILE_PATH, "w", encoding="utf-8") as file:
              json.dump(data, file, indent=2, ensure_ascii=False)
        except:
          print("Une erreur est survenue lors du sauvegarde des mouvements.")
        

    # Methode pour l'entrée de stock d'un produit
    def entry_stock(self, name, quantity):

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
            movement = {
                "produit": name,
                "entry_stock": quantity,
                "date": datetime.now().strftime("%d/%m/%Y à %H:%M:%S")
            }
            self._save_stock_movements(movement)
            return True
        else:
            return "Une erreur est survenue lors du sauvegarde dans le fichier"


    # Methode pour la sortie de stock d'un produit
    def out_of_stock(self, name, quantity):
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
            movement = {
                "produit": name,
                "out_of_stock": quantity,
                "date": datetime.now().strftime("%d/%m/%Y à %H:%M:%S")
            }
            self._save_stock_movements(movement)
            return True
        else:
            return "Une erreur est survenue lors du sauvegarde dans le fichier"


    # Methode pour obtenir les produits en alerte de stock
    def get_low_stock_products(self):
        products = [product for product in self.products_data if product.get('min_quantity') > product.get('quantity')]
        return products

    # Valorisation du stock : Calcul de la valeur totale
    def stock_valuation(self):
        products = [{'nom' : product.get('name'), 'quantité' : product.get('quantity'), 'prix' : product.get('price'), 'total' : product.get('quantity') * product.get('price')} for product in self.products_data]
        return products
    
    # Historique de mouvements
    def stock_history(self):
        return self.stock_movements['movements']
        
     