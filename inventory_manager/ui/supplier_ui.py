# Importations concernant les fournisseurs
from services.supplier_service import SupplierService

def supplier_ui():
    supplier_service = SupplierService()

    print('='*20, "Gestion de Fournisseurs", '='*20)

    print("\n 1. Afficher tous les fournisseurs")
    print(" 2. Ajouter un fournisseur")
    print(" 3. Modifier un fournisseur")
    print(" 4. Supprimer un fournisseur")
    print(" 5. Associer un fournisseur à un produit")
    print(" 6. Afficher les produits par fournisseur")
    print(" 7. Quitter le programme\n")

    while True:
        choix = input("Veuillez choisir entre 1 et 7 : ")
        if choix not in ['1', '2', '3', '4', '5', '6', '7']:
            continue
        else:
            break

    match choix:
        case '1':
            print('\n', '='*10, "Liste de tous les Fournisseurs", '='*10)
            
            all_suppliers = supplier_service.get_all_suppliers()
            for supplier in all_suppliers:
                print(supplier)

        case '2':
            print('\n', '='*10, "Ajout d'un nouveau fournisseur", '='*10)

            name = input("\nEntrez le nom du fournisseur : ")
            contact_person = input("Entrez le contact d'un proche du fournisseur : ")
            email = input("Entrez l'email du fournisseur : ")
            phone = input("Entrez le numéro du téléphone du fournisseur : ")
            address = input("Entrez l'adresse du fournisseur : ")

            success = supplier_service.add_supplier(None, name, email, phone, contact_person, address)
            if success == True:
                print("Ajout du nouveau fournisseur a été une réussite.")
            else:
                print("Opération de l'ajout du nouveau fournisseur a été un echec.")
                print(success[1][0])

        case '3':
            print('\n', '='*10, "Modification du fournisseur", '='*10)

            supplier_name = input("\nVeuillez entrer le nom du fournisseur que vous voulez modifier : ")

            new_name = input("Entrez le nouveau nom de la fournisseur : ")
            new_contact_person = input("Entrez le nouveau contact du proche du fournisseur : ")
            new_email = input("Entrez le nouveau email du fournisseur : ")
            new_phone = input("Entrez le nouveau numéro du téléphone du fournisseur : ")
            new_address = input("Entrez la nouvelle adresse du fournisseur : ")

            new_data = {}

            if new_name:
                new_data['name'] = new_name
            if new_contact_person:
                new_data['contact_person'] = new_contact_person
            if new_email:
                new_data['email'] = new_email
            if new_phone:
                new_data['phone'] = new_phone
            if new_address:
                new_data['address'] = new_address

            result = supplier_service.update_supplier(supplier_name, **new_data)
            print(result)
        case '4':
            print('\n', '='*10, "Suppression d'un fournisseur par son nom", '='*10)

            supplier_name = input("\nVeuillez entrer le nom du fournisseur que vous voulez supprimer : ")
            result = supplier_service.delete_supplier(supplier_name)
            print(result)

        case '5':
            print('\n', '='*10, "Association d'un catégorie à un produit", '='*10)

            try:
                supplier_id = int(input("\nEntrez l'ID du fournisseur : "))
                product_id = int(input("Entrez l'ID du produit : "))
            except ValueError:
                print("Erreur : La valeur de l'identifiant du fournisseur ou du produit n'est pas un nombre entier.")
                return

            result = supplier_service.association_supplier_product(supplier_id, product_id)
            if result:
                print(result)
            else:
                print("L'association entre fournisseur et produit a été un echec.")
        
        case '6':
            print('\n', '='*10, "Affichage de tous les produits groupés par fournisseurs", '='*10)

            supplier_service.display_products_by_supplier()
        
        case '7':
            return

