import json
import os
from config import settings

class DataManager:
    
    def __init__(self):
        self.data_file = settings.DATA_FILE_PATH
        self._data_file_isExist()
        
    # Methode pour verifier si le dossier data existe sinon le créer
    def _data_file_isExist(self):
        if not os.path.exists(self.data_file):
            os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
            initial_data = {
                "products" : [],
                "categories" : [],
                "suppliers" : []
            }
            
            self._data_save(initial_data)


    # Methode pour charger les données depuis le fichier json
    def _load_data(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as file:
                return json.load(file)
        except Exception as e:
            print(f"Erreur lors du chargement des données : {e}")
            return {
                    "products" : [],
                    "categories" : [],
                    "suppliers" : []
                }
            
            
    # Methode pour sauvegarder les données dans le fichier json
    def _data_save(self, data):
        with open(self.data_file, 'w', encoding='utf-8') as file:
           json.dump(data, file, indent=2, ensure_ascii=False)
            
    # Methode pour recuperer toutes les données d'une entité
    def get_all(self, entity):
        data = self._load_data()
        return data.get(entity, [])
    
    # Methode pour ajouter une nouvelle entité
    def save_entity(self, entity, entity_data):
        data = self._load_data()
        data[entity].append(entity_data)
        self._data_save(data) 
        
        
    # Methode pour modifier un element d'une entité
    def update_entity(self, entity, entity_id, new_data):
        data = self._load_data()
        for entite in data[entity]:
            if entite['id'] == entity_id:
                entite.update(new_data)
                self._data_save(data)
                return True
        return False
    
    # Methode pour supprimer un element d'une entité
    def delete_entity(self, entity, entity_id=None, entity_name=None):
        data = self._load_data()
        initial_len = len(data[entity])
        
        data[entity] = [entite for entite in data[entity] if entite['id'] != entity_id or entite['name'] != entity_name]
        
        if len(data[entity]) < initial_len:
            self._data_save(data)
            return True
        else:
            return False
