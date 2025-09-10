from services.data_manager import DataManager
from models.product import Product

from config.settings import DATA_FILE_PATH
class ProductService(Product):
    def __init__(self):
        self.data_manager = DataManager()
        self.products = self._load_products()
        
    # Methode pour charger les produits
    def _load_products(self):
        products_data = self.data_manager.get_all('products')
        return [Product(**product_data) for product_data in products_data]
    
    #  Methode pour obtenir tous les produits
    def get_all_products(self):
        return self.products
    
    # Methode pour obtenir un produit avec son nom
    def get_product_by_name(self, product_name):
        for product in self.products:
            product_dict = product.to_dict()
            if product_dict['name'] == product_name:
                return product
        return None
    
    # Methode pour ajouter un produit
    def add_product(self, name, description, category_id, supplier_id, price, cost, quantity, min_quantity, sku="", id=None):

        product_to_add = {
                    'name' : name,
                    'description' : description,
                    'category_id' : category_id,
                    'supplier_id' : supplier_id,
                    'price' : price,
                    'cost' : cost,
                    'quantity' : quantity,
                    'min_quantity' : min_quantity,
                    'sku' : sku
                }
        
        product = Product(**product_to_add)
        
        errors = product.validate()
        if errors:
            return None, errors
    
        product_dict = product.to_dict()
        self.products.append(product)
        self.data_manager.save_entity('products', product_dict)
        
        
    # Methode pour modifier un produit
    def update_product(self, name, **update_data):
        product = self.get_product_by_name(name)
        
        if not product:
            return None, ['Produit non retrouvé']
        
        product.update(**update_data)
        
        errors = product.validate()
        if errors:
            return None; errors
        
        product_dict = product.to_dict()
        success = self.data_manager.update_entity('products', product_dict['id'], product_dict)
        
        if success:
            return product_dict, []
        else:
            None , ["Echec : la modification n'a pas été faites."]
        
    # Methode pour supprimer un produit
    def delete_product(self, product_id):
        pass

    
    # def get_low_stock_products(self, min_quantity):
    #     pass
            
    