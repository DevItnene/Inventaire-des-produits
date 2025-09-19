# Importations concernant le formateur
from utils.formatters import tabulate_dict_data

# Importations concernant les produits
from ui.product_ui import product_ui
from models.product import Product
from services.product_service import ProductService

# Importations concernant les categories
from ui.category_ui import category_ui

from models.category import Category
from services.category_service import CategoryService

# Importations concernant les fournisseurs
from ui.supplier_ui import supplier_ui
from models.supplier import Supplier
from services.supplier_service import SupplierService

# Importations concernant la gestion de stock
from services.stock_service import StockService

# Importations concernant les reports
from services.report_service import ReportService


def test_product_operations():
    print("======== GESTION D'INVENTAIRE ========")
    product_service = ProductService()

    product_ui()

    # Afficher tous les produits
    # all_products = product_service.get_all_products()
    # print("\n La liste de tous les produits")
    # for product in all_products:
    #     print(f"- {product.name} : Stock: {product.quantity}, Prix : {product.price} Fcfa")


    # Rechercher un produit
    # print("======== Resultat de la recherche par nom ========")
    # result_by_product_name = product_service.get_product_by_name("Fanta")
    # print(result_by_product_name[0])

    # print("======== Resultat de la recherche par id de categorie ========")
    # results_by_category_id = product_service.get_product_by_name(category_id=1)
    # for product in results_by_category_id:
    #     print(product)
    

    # Ajouter un produit
    # success = product_service.add_product(name='Pepsi', description='Boisson', category_id=1, supplier_id=1, price=500, cost=300, quantity=50, min_quantity=10, sku='Bo-En-50-30')
    # if success:
    #     print("Produit ajouté avec succès:")


    # Modifier un produit
    # success, errors = product_service.update_product(name='Cocktail', quantity=4)
    # if success:
    #     print("Modification reussie !")
    # elif errors:
    #     print(errors[0])


    # Supprimer un produit
    # delete = product_service.delete_product('Fanta')
    # if delete:
    #     print('Suppression reussie.')
    # else:
    #     print('La suppression a été un echec.', delete)


    # print("=========================================================")

    category_service = CategoryService()

    # category_ui()

    # Afficher toute les categories
    # all_categories = category_service.get_all_categories()
    # print("\n La liste de toute les categories")
    # for category in all_categories:
    #     print(category)


    # Ajouter une categorie
    # success = category_service.add_category(None, 'Gazeuse', "Boissons dont l'ingrediants a des produits gazeuses")
    # if success == True:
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
    # result = category_service.association_categorie_product(1757717558642, 2)
    # if result:
    #     print(result)
    # else:
    #     print("L'association entre categorie et produit n'a pas été une réussite")
    
    
    # Afficher les produits par categorie
    # category_service.display_products_by_category()
    
    
    # print("=========================================================")
    
    supplier_service = SupplierService()

    # supplier_ui()
    
    # Afficher tous les fournisseurs
    # all_suppliers = supplier_service.get_all_suppliers()
    # print("\n La liste de toute les fournisseurs")
    # for supplier in all_suppliers:
    #     print(supplier)


    # Ajouter un fournisseur
    # success = supplier_service.add_supplier(None, 'Nourene', 'nourene@gmail.com', None, "Rue de 40m")
    # if success == True:
    #     print("Ajout d'un nouveau fournisseur a été une réussite.")
    # else:
    #     print("Operation de l'ajout d'un nouveau fournisseur a été un echec.")
    #     print(success[1][0])
    
    
    # Modifier un fournisseur
    # result = supplier_service.update_supplier('Ramadane', name="Djour")
    # print(result)
    
    
    # Suppression d'un fournisseur par son nom
    # result = supplier_service.delete_supplier('Djour')
    # print(result)
    
    
    # Associer un fournisseur a un produit
    # result = supplier_service.association_supplier_product(2, 1757791546775)
    # if result:
    #     print(result)
    # else:
    #     print("L'association entre fournisseur et produit n'a pas été une réussite")
    
    
    # Afficher les produits par fournisseurs
    # supplier_service.display_products_by_supplier()
    

    # print("=========================================================")


    stock_service = StockService()

    # Mettre a jour des stocks

    # print("============ Entrée de stocks ============")

    # result = stock_service.entry_stock('Cocktail', 12)

    # if result == True:
    #     print("Produit revitailler avec succès.")
    # else:
    #     print(result)


    # print("============ Sortie de stocks ============")
    # result = stock_service.out_of_stock('Fanta', 17)

    # if result == True:
    #     print("Produit sortie avec succès.")
    # else:
    #     print(result)


    # print("============ Produits en alerte de stocks ============")
    # alert_products = stock_service.get_low_stock_products()
    # if alert_products:
    #     for product in alert_products:
    #         print(f" - id : {product.get('id')}\n - nom : {product.get('name')}\n - quantité : {product.get('quantity')}\n - prix : {product.get('price')}\n - stock minimum : {product.get('min_quantity')}\n")
    # else:
    #     print("Aucun produit n'est en alerte de stock.")
    

    # print("============ Valorisation de stocks ============")
    # result = stock_service.stock_valuation()
    # tabulate_dict_data(result)
    
    
    # print("============ Mouvements de stocks ============")
    # movements = stock_service.stock_history()
    # tabulate_dict_data(movements)
    
    
    report_service = ReportService()
    
    # print("============ Rapport d'inventaire du stock ============")
    # tabulate_dict_data(report_service.stock_inventory_report())
    
    
    # print("============ Produit le plus/moins vendu ============")
    # tabulate_dict_data(report_service.more_less_sold_products())
    
    
    # print("============ Valorisation de stock total ============")
    # tabulate_dict_data(report_service.valuation_of_stocks())


    # print("============ Exporter des rapports en CSV ============")
    # report_service.export_report()
    

    
    
    
test_product_operations()

