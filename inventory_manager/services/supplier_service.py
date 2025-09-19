from services.data_manager import DataManager
from models.supplier import Supplier

class SupplierService(Supplier):
    def __init__(self):
        self.data_manager = DataManager()
        self.suppliers = self._load_suppliers()
        self.products_data = self.data_manager.get_all('products')

    
    # Methode pour charger les fournisseurs
    def _load_suppliers(self):
        suppliers_data = self.data_manager.get_all('suppliers')
        return [Supplier(**supplier) for supplier in suppliers_data]

    #  Methode pour renvoyer toutes les fournisseurs
    def get_all_suppliers(self):
        return self.suppliers

    # Methode pour ajouter un fournisseur
    def add_supplier(self, id, name, email=None,  phone=None,  contact_person=None, address=None):
        new_supplier = {
            'id' : id,
            'name' : name,
            'email' : email,
            'phone' : phone,
            'contact_person' : contact_person,
            'address' : address,
        }

        supplier = Supplier(**new_supplier)

        errors = supplier.validate()
        if errors:
            return None, errors

        supplier_dict = supplier.to_dict()
        self.suppliers.append(supplier)
        self.data_manager.save_entity('suppliers', supplier_dict)

        return True
        
    # Methode pour modifier un fournisseur par son nom
    def update_supplier(self, supplier_name, **update_data):
        success = None
        suppliers_keys = []
        invalides_keys = []

        for supplier in self.suppliers:
            for supp_key in supplier.to_dict().keys():
                suppliers_keys.append(supp_key)
            break
        
        for key in update_data.keys():
            if key not in suppliers_keys:
                invalides_keys.append(key)
        
        if invalides_keys:
            return False, f"Clés invalides : {', '.join(invalides_keys)}. Clés valides : {', '.join(suppliers_keys)}"

        for supplier in self.suppliers:
            supplier_dict = supplier.to_dict()
            
            if supplier_name == supplier_dict.get('name'):
                supplier_dict.update(**update_data)
                success = self.data_manager.update_entity('suppliers', supplier_dict.get('id'), supplier_dict)
                break
                
        if success:
            return "Modification reussie !"
        else:
            return f"Modification a echoué ! car le fournisseur {supplier_name} n'existe pas !"

    # Methode pour supprimer un fournisseur
    def delete_supplier(self, supplier_name):
        success = None
        for supplier in self.suppliers:
            supplier_dict = supplier.to_dict()
            
            if supplier_name == supplier_dict.get('name'):
                self.data_manager.delete_entity('suppliers', supplier_dict.get('id'), supplier_dict.get('name'))
                success = True
                break
        
        if success:
            return "Suppression reussie !"
        else:
            return f"Erreur est survenue lors de la suppression ou le fournisseur {supplier_name} n'existe pas."


    # Methode pour associer un fournisseur a un produit
    def association_supplier_product(self, source_entity_id, destination_entity_id ):
        result = self.data_manager.association_entity('suppliers', 'products', source_entity_id, destination_entity_id, target_key="supplier_id")

        return result
    
    # Methode pour afficher les produits par fournisseurs
    def display_products_by_supplier(self):
        suppliers = [supplier.to_dict() for supplier in self.suppliers]
        print("Affichage de tous les produits groupés par fournisseur :")
        
        for supplier in suppliers:
            products = [product for product in self.products_data if product.get('supplier_id') == supplier.get('id')]
            print(f"\nFournisseur {supplier.get('id')} :")
            for product in products:
                print(f" - {product.get('id')} : quantité {product.get('quantity')}, prix {product.get('price')} Fcfa")


