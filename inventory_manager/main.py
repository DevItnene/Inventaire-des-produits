# Importations concernant les produits
from services.product_service import ProductService
from models.product import Product

# Importations concernant les categories
from services.category_service import CategoryService
from models.category import Category

def test_product_operations():
    print("======== GESTION D'INVENTAIRE ========")
    product_service = ProductService()

    # Afficher tous les produits
    # all_products = product_service.get_all_products()
    # print("\n La liste de tous les produits")
    # for product in all_products:
    #     print(f"- {product.name} : Stock: {product.quantity}, Prix : {product.price} Fcfa")


    # Rechercher un produit
    # print("======== Resultat de la recherche ========")
    
    # result_by_product_name = product_service.get_product_by_name("Fanta")
    # print(result_by_product_name[0])

    # results_by_category_id = product_service.get_product_by_name(category_id=1)
    # for product in results_by_category_id:
    #     print(product)
    

    # Ajouter un produit
    # success = product_service.add_product(name='Sprite', description='Boisson', category_id=1, supplier_id=1, price=500, cost=300, quantity=50, min_quantity=10, sku='Bo-En-50-30')
    # if success:
    #     print("Produit ajouté avec succès:")


    # Modifier un produit
    # success, errors = product_service.update_product(name='Cocktail', price=400)
    # if success:
    #     print("Modification reussie !")
    # elif errors:
    #     print(errors[0])


    # Supprimer un produit
    # delete = product_service.delete_product('Fanta')
    # if delete:
    #     print('Suppression reussie.')
    # else:
    #     print('La suppression a été un echec.')


    # print("=========================================================")

    category_service = CategoryService()

    # Afficher toute les categories
    # all_categories = category_service.get_all_categories()
    # print("\n La liste de toute les categories")
    # for category in all_categories:
    #     print(category)


    # Ajouter une categorie
    # success = category_service.add_category(None, 'Gazeuse', "Boissons dont l'ingrediants a des produits gazeuses")
    # if success:
    #     print("Ajout d'une nouvelle catégorie a été une réussite.")
    # else:
    #     print("Operation de l'ajout d'une nouvelle catégorie a été un echec.")
    

    # Modifier une categorie
    # result = category_service.update_category('Gazeuse', name='Alcoolique')
    # print(result)


    # Suppression d'une categorie par son nom
    # result = category_service.delete_category('Gazeuse')
    # print(result)
    
    
    # Associer une categorie a un produit
    # result = category_service.association_categorie_product('categories', 'products', 1757717558642, 2)
    # if result:
    #     print(result)
    # else:
    #     print("L'association entre categorie et produit n'a pas été une réussite")
    
    
    # Afficher les produits par categorie
    category_service.display_products_by_category()
    
    

    
test_product_operations()

