# Importations concernant les stocks
from services.stock_service import StockService

# Importations concernant le formateur
from utils.formatters import tabulate_dict_data

def stock_ui():
    stock_service = StockService()

    print('='*20, "Gestion de Stock", '='*20)

    print("\n 1. Afficher les mouvements du stock")
    print(" 2. Opération d'entrée en stock")
    print(" 3. Opération de sortie de stock")
    print(" 4. Afficher tous les produits en alertes de stock")
    print(" 5. Valorisation du stock disponible par produit")
    print(" 6. Quitter le programme\n")

    while True:
        choix = input("Veuillez choisir entre 1 et 6 : ")
        if choix not in ['1', '2', '3', '4', '5', '6']:
            continue
        else:
            break

    match choix:
        case '1':
            print('\n', '='*10, "Affichage des mouvements du stock", '='*10)
            
            movements = stock_service.stock_history()
            tabulate_dict_data(movements)

        case '2':
            print('\n', '='*10, "Opération d'entrée en stock", '='*10)

            product_name = input("Entrez le nom du produit : ")
            try:
                quantity = int(input("Entrez la quantité d'entrée : "))
            except ValueError:
                print("Valeur invalide")
                return

            result = stock_service.entry_stock(product_name, quantity)

            if result == True:
                print("Produit revitailler avec succès.")
            else:
                print(result)

        case '3':
            print('\n', '='*10, "Opération de sortie de stock", '='*10)

            product_name = input("Entrez le nom du produit : ")
            try:
                quantity = int(input("Entrez la quantité de sortie : "))
            except ValueError:
                print("Valeur invalide")
                return

            result = stock_service.out_of_stock(product_name, quantity)

            if result == True:
                print("Produit sortie avec succès.")
            else:
                print(result)

        case '4':
            print('\n', '='*10, "Afficher tous les produits en alertes de stock", '='*10)

            alert_products = stock_service.get_low_stock_products()
            if alert_products:
                for product in alert_products:
                    print(f" - id : {product.get('id')}\n - nom : {product.get('name')}\n - quantité : {product.get('quantity')}\n - prix : {product.get('price')}\n - stock minimum : {product.get('min_quantity')}\n")
            else:
                print("Aucun produit n'est en alerte de stock.")

        case '5':
            print('\n', '='*10, "Valorisation du stock disponible par produit", '='*10)

            result = stock_service.stock_valuation()
            tabulate_dict_data(result)
        
        case '6':
            return

