from services.data_manager import DataManager
from models.product import Product

from config.settings import DATA_FILE_PATH
class ProductService(Product):
    def __init__(self):
        self.data_manager = DataManager()
        self.products = self._load_products()
        
    
    def _load_products(self):
        products_data = self.data_manager.get_all('products')
        return [Product(**product_data) for product_data in products_data]
    
    def get_all_products(self):
        return self.products
    
    def get_product_by_id(self, product_id):
        products = self.products
        for product in self.products:
            product_dict = product.to_dict()
            if product_dict['id'] == product_id:
                return product
        return None
    
    def create_product(self):
        pass
    
    def update_product(self, product_id, update_data):
        pass
    
    def delete_product(self, product_id):
        pass
    
    def get_product_by_category(self, category_id):
        pass
    
    def get_low_stock_products(self, min_quantity):
        pass
            
    