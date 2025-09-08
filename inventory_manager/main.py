from services.data_manager import display_json_content, save_data
from services.product_service import Product_Service
def test_data_manager():
    display_json_content()
    

produit = Product_Service().add_product()
