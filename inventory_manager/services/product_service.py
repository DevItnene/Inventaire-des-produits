from services.data_manager import DataManager
from models.product import Product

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
    
    # Methode pour obtenir un produit par son nom, id de sa categorie ou son sku
    def get_product_by_name(self, product_name=None, category_id=None, sku=None):
        result = []
        for product in self.products:
            product_dict = product.to_dict()
            if product_dict.get('name') == product_name or product_dict.get('category_id') == category_id or product_dict.get('sku') == sku:
                result.append(product)
        if result:
            return result

        return None
    
    # Methode pour ajouter un produit
    def add_product(self, name, description, category_id, supplier_id, price, cost, quantity, min_quantity, sku="", id=None):

        new_product = {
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
        
        product = Product(**new_product)
        
        errors = product.validate()
        if errors:
            return None, errors
    
        product_dict = product.to_dict()
        self.products.append(product)
        self.data_manager.save_entity('products', product_dict)

        return True
                
    # Methode pour modifier un produit
    def update_product(self, name, **update_data):
        product = self.get_product_by_name(name)[0]
        
        if not product:
            return None, ['Produit non retrouvé']
        
        product.update(**update_data)
        
        errors = product.validate()
        if errors:
            return None, errors
        
        product_dict = product.to_dict()
        success = self.data_manager.update_entity('products', product_dict.get('id'), product_dict)
        
        if success:
            return product_dict, []
        else:
            None , ["Echec : la modification n'a pas été faites."]
        
    # Methode pour supprimer un produit
    def delete_product(self, product_name):
        # product = self.get_product_by_name(product_name)[0].to_dict()
        # print(product)
        # print(type(product))
        try:
            product = self.get_product_by_name(product_name)[0].to_dict()
            return self.data_manager.delete_entity(entity='products', entity_id=product.get('id'), entity_name=product.get('name'))
        except AttributeError:
            return False


    # def get_low_stock_products(self, min_quantity):
    #     pass
            
    