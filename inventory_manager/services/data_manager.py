import json
from config.settings import INVENTORY_FILE_PATH

def load_data():
    try:
        if INVENTORY_FILE_PATH.exists():
            with open(INVENTORY_FILE_PATH, 'r', encoding='utf-8') as file:
                return json.load(file)
        else:
            return {
                "products" : {},
                "categories" : {},
                "suppliers" : {}
            }
    except Exception as e:
        print(f"Erreur lors du chargement des données : {e}")
        return {
                "products" : {},
                "categories" : {},
                "suppliers" : {}
            }
    
def save_data(data):
    try:
        with open(INVENTORY_FILE_PATH, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
            return True
    except Exception as e:
        print(f"Erreur lors de la sauvegarde : {e}")
        return False
        
def display_json_content():
    data = load_data()
    print("Contenu du fichier inventory.json")
    print(json.dumps(data, indent=4, ensure_ascii=False))
            