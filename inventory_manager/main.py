from services.product_service import ProductService
from models.product import Product

def test_product_operations():
    print("======== GESTION D'INVENTAIRE ========")
    product_service = ProductService()
    
    print("\n La liste de tous les produits")
    
    all_products = product_service.get_all_products()

    fanta = product_service.get_product_by_id(1)
    print(fanta)
    # for product in all_products:
    #     print(f"-{product.name} : ${product.price} (Stock: {product.quantity})")
        
    
test_product_operations()

