from services.product_service import ProductService
from models.product import Product

def test_product_operations():
    print("======== GESTION D'INVENTAIRE ========")
    product_service = ProductService()
    
    
    # product_service.add_product()
    
    resultat = product_service.update_product(name='Cocktail', price=550)
    print(resultat)
    
    
    # all_products = product_service.get_all_products()
    
    # print("\n La liste de tous les produits")
    # for product in all_products:
    #     print(f"-{product.name} : ${product.price} (Stock: {product.quantity})")
    
        
    
test_product_operations()

