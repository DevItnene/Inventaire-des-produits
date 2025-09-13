from services.data_manager import DataManager
from models.category import Category

class CategoryService(Category):
    def __init__(self):
        self.data_manager = DataManager()
        self.categories = self._load_categories()
        self.products_data = self.data_manager.get_all('products')

    
    # Methode pour charger les categories
    def _load_categories(self):
        categories_data = self.data_manager.get_all('categories')
        return [Category(**category) for category in categories_data]

    #  Methode pour renvoyer toutes les categories
    def get_all_categories(self):
        return self.categories

    # Methode pour ajouter une categorie
    def add_category(self, id, name, description):
        new_category = {
            'id' : id,
            'name' : name,
            'description' : description
        }

        category = Category(**new_category).to_dict()

        try:
            self.categories.append(category)
            self.data_manager.save_entity('categories', category)
            return True
        except Exception as e:
            print(f"Une erreur est survenue lors de l'ajout de la nouvelle categorie : {e}")
            return False
        
    # Methode pour modifier une categorie par son nom
    def update_category(self, category_name, **update_data):
        success = None
        for category in self.categories:
            category_dict = category.to_dict()
            
            if category_name == category_dict['name']:
                category_dict.update(**update_data)
                success = self.data_manager.update_entity('categories', category_dict['id'], category_dict)
                break
   
        if success:
            return "Modification reussie !"
        else:
            return "Modification a echoué !"

    # Methode pour supprimer une categorie
    def delete_category(self, category_name):
        success = None
        for category in self.categories:
            category_dict = category.to_dict()
            
            if category_name == category_dict['name']:
                self.data_manager.delete_entity('categories', category_dict['id'], category_dict['name'])
                success = True
                break
        
        if success:
            return "Suppression reussie !"
        else:
            return "Erreur est survenue lors de la suppression ou la categorie n'existe pas."


    # Methode pour associer une categorie a un produit
    def association_categorie_product(self, source_entity, destination_entity, source_entity_id, destination_entity_id):
        result = self.data_manager.association_entity(source_entity, destination_entity, source_entity_id, destination_entity_id, target_key="category_id")

        return result
    
    # Methode pour afficher les produits par categories
    def display_products_by_category(self):
        categories = [category.to_dict() for category in self.categories]
        print("Affichage de tous les produits groupés par catégorie :")
        
        for category in categories:
            products = [product for product in self.products_data if product.get('category_id') == category['id']]
            print(f"\nCatégorie {category['name']} :")
            for product in products:
                print(f" - {product['name']} : quantité {product['quantity']}, prix {product['price']} Fcfa")


