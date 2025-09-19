# Importations concernant les categories
from services.category_service import CategoryService

def category_ui():
    category_service = CategoryService()

    print('='*20, "Gestion de Catégories", '='*20)

    print("\n 1. Afficher toutes les Catégories")
    print(" 2. Ajouter une catégorie")
    print(" 3. Modifier une catégorie")
    print(" 4. Supprimer une catégorie")
    print(" 5. Associer une catégorie à un produit")
    print(" 6. Afficher les produits par catégorie")
    print(" 7. Quitter le programme\n")

    while True:
        choix = input("Veuillez choisir entre 1 et 7 : ")
        if choix not in ['1', '2', '3', '4', '5', '6', '7']:
            continue
        else:
            break

    match choix:
        case '1':
            print('\n', '='*10, "Liste de toute les Catégories", '='*10)
            all_categories = category_service.get_all_categories()
            for category in all_categories:
                print(category)

        case '2':
            print('\n', '='*10, "Ajout d'une nouvelle catégorie", '='*10)

            name = input("\nVeuillez saisir le nom de la catégorie : ")
            description = input("Veuillez saisir la description de la catégorie : ")

            success = category_service.add_category(None, name, description)
            if success == True:
                print("Une nouvelle catégorie a été ajouté avec succès.")
            else:
                print("Opération de l'ajout d'une nouvelle catégorie a été un echec.")

        case '3':
            print('\n', '='*10, "Modification d'une catégorie", '='*10)

            product_name = input("\nVeuillez entrer le nom de la catégorie que vous voulez modifier : ")

            new_name = input("Entrez le nouveau nom de la catégorie : ")
            new_description = input("Entrez la nouvelle description de la catégorie : ")

            result = category_service.update_category(product_name, name=new_name, description=new_description)
            print(result)
        case '4':
            print('\n', '='*10, "Suppression d'une catégorie par son nom", '='*10)

            product_name = input("\nVeuillez entrer le nom de la catégorie que vous voulez supprimer : ")
            result = category_service.delete_category(product_name)
            print(result)

        case '5':
            print('\n', '='*10, "Association d'une catégorie à un produit", '='*10)

            try:
                category_id = int(input("\nEntrez l'ID de la catégorie : "))
                product_id = int(input("Entrez l'ID du produit : "))
            except ValueError:
                print("Erreur : La valeur de l'identifiant de la catégorie ou du produit n'est pas un nombre entier.")
                return

            result = category_service.association_categorie_product(category_id, product_id)
            if result:
                print(result)
            else:
                print("L'association entre catégorie et produit a été un echec.")
        
        case '6':
            print('\n', '='*10, "Affichage de tous les produits groupés par catégorie", '='*10)

            category_service.display_products_by_category()
        
        case '7':
            return

