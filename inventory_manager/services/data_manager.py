import json
import os
from config import settings
from utils.validators import isIdExist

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
            
    
    # Methode pour retourner toutes les entités
    def get_all_entities(self):
        all_data = self._load_data()
        return all_data 
    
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
        
    # Methode pour associer un element d'une entité a un autre element d'une autre entité
    def association_entity(self, source_entity, destination_entity, source_entity_id, destination_entity_id, target_key):
        data = self._load_data()
        try:
            valide, entity = isIdExist(data, source_entity, source_entity_id)
        except:
            print(f"Aucun(e) {source_entity} ne possède l'identifiant (id) : {source_entity_id}")
            return None
        
        try:
            valide, entity = isIdExist(data, destination_entity, destination_entity_id)
            if valide:
                for product in data[destination_entity]:
                    if destination_entity_id == product['id']:
                        entity.update({target_key : source_entity_id})
                        product.update(entity)
                        self._data_save(data)
                        return f"L'element de {source_entity} avec l'identifiant {source_entity_id} a été associer à l'element de {destination_entity} avec l'identifiant {destination_entity_id}"
        except:
            print(f"Aucun {destination_entity} ne possède l'identifiant (id) : {destination_entity_id}.")
            return None
        
        
        