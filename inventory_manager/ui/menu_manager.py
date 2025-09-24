# Importations concernant la formatages des donnees
from utils.formatters import tabulate_dict_data

# Importations concernant la gestion de produits
from services.product_service import ProductService
from ui.product_ui import product_ui

# Importations concernant la gestion de categories
from services.category_service import CategoryService
from ui.category_ui import category_ui

# Importations concernant la gestion de fournisseurs
from services.supplier_service import SupplierService
from ui.supplier_ui import supplier_ui

# Importations concernant la gestion de stock
from services.stock_service import StockService
from ui.stock_ui import stock_ui

# Importations concernant les rapports
from services.report_service import ReportService
from ui.report_ui import report_ui


def menu_manager():
    print("\n", "="*30, "GESTION D'INVENTAIRE", "="*30, "\n")

    print("="*30, "Menu Général", "="*30, "\n")

    print("1. Gestion de Produit")
    print("2. Gestion de Catégorie")
    print("3. Gestion de Fournisseur")
    print("4. Gestion de Stock")
    print("5. Rapports et Statistiques")
    print("6. Quitter le programme\n")

    while True:
      choix = input("Veuiillez saisir votre choix : ")
      if choix not in ['1', '2', '3', '4', '5', '6']:
        print("Erreur : choix invalide, choississez entre 1 et 6 !\n")
      else:
        break

    if choix == '1':
        product_service = ProductService()
        product_ui()
    elif choix == '2':
        category_service = CategoryService()
        category_ui()
    elif choix == '3':
        supplier_service = SupplierService()
        supplier_ui()
    elif choix == '4':
        stock_service = StockService()
        stock_ui()
    elif choix == '5':
        report_service = ReportService()
        report_ui()
    elif choix == '6':
        return

menu_manager()

