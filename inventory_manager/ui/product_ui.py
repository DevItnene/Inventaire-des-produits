# Importations concernant les produits
from services.product_service import ProductService

def product_ui():
    product_service = ProductService()

    print('='*20, "Gestion de Produits", '='*20)

    print("\n 1. Afficher tous les produits")
    print(" 2. Ajouter un produit")
    print(" 3. Modifier un produit")
    print(" 4. Supprimer un produit")
    print(" 5. Rechercher un produit par son nom, category_id ou SKU")
    print(" 6. Quitter le programme\n")

    while True:
        choix = input("Veuillez choisir entre 1 et 6 : ")
        if choix not in ['1', '2', '3', '4', '5', '6']:
            continue
        else:
            break

    match choix:
        case '1':
            print('\n', '='*10, "Liste de tous les Produits", '='*10)
            
            all_products = product_service.get_all_products()
            for product in all_products:
                print(f" - {product.name} : Stock: {product.quantity}, Prix : {product.price} Fcfa")

        case '2':
            print('\n', '='*10, "Ajout d'un nouveau produit", '='*10)

            name = input("\nEntrez le nom du produit : ")
            description = input("Entrez la description du produit : ")
            cost = input("Entrez le prix d'achat du produit : ")
            price = input("Entrez le prix de vente du produit : ")
            quantity = input("Entrez la quantité du produit : ")
            min_quantity = input("Entrez la quantité minimale du produit : ")

            success = product_service.add_product(name=name, description=description, category_id=None, supplier_id=None, price=int(price), cost=int(cost), quantity=int(quantity), min_quantity=int(min_quantity))
            if success:
                print("Produit ajouté avec succès:")

        case '3':
            print('\n', '='*10, "Modification du produit", '='*10)

            product_name = input("\nVeuillez entrer le nom du produit que vous voulez modifier : ")

            new_name = input("Entrez le nouveau nom du produit : ")
            new_description = input("Entrez la nouvelle description du produit : ")
            new_cost = input("Entrez le nouveau prix d'achat du produit : ")
            new_price = input("Entrez le nouveau prix de vente du produit : ")
            new_min_quantity = input("Entrez la nouvelle quantité minimale du produit : ")

            new_data = {}

            if new_name:
                new_data['name'] = new_name
            if new_description:
                new_data['description'] = new_description
            if new_cost:
                new_data['cost'] = int(new_cost)
            if new_price:
                new_data['price'] = int(new_price)
            if new_min_quantity:
                new_data['min_quantity'] = int(new_min_quantity)

            success, errors = product_service.update_product(name=product_name, update_data=new_data)
            if success != None or success != '':
                print("Modification reussie !")
            elif errors:
                print(errors[0])
        case '4':
            print('\n', '='*10, "Suppression d'un fournisseur par son nom", '='*10)

            supplier_name = input("\nVeuillez entrer le nom du fournisseur que vous voulez supprimer : ")
            result = supplier_service.delete_supplier(supplier_name)
            print(result)
        
        case '5':
            print('\n', '='*10, "Affichage de tous les produits groupés par fournisseurs", '='*10)

            supplier_service.display_products_by_supplier()
        
        case '6':
            return

