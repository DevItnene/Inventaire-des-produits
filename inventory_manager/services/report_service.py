from services.data_manager import DataManager
from services.stock_service import StockService
from config.settings import INVENTORY_REPORT_FILE_PATH, MORE_LESS_SOLD_PRODUCT_FILE_PATH, VALUATION_OF_STOCKS_FILE_PATH
from utils.formatters import tabulate_dict_data
import pandas as pd

class ReportService:
    
  def __init__(self):
    self.data_manager = DataManager()
    self.stock_service = StockService()
    self.all_data_entities = self.data_manager.get_all_entities()
    self.stock_movements = self.stock_service.stock_history()
    
    
  def stock_inventory_report(self):

    products = self.all_data_entities['products']
    movements = self.stock_movements
    for product in products:
      product['entry'] = 0
      product['out'] = 0
        
    for product in products:
      for mvt in movements:
          if product.get('name') == mvt.get('produit'):
            if mvt.get('entry_stock') != None:
              product['entry'] += mvt['entry_stock']
            elif mvt.get('out_of_stock') != None:
              product['out'] += mvt['out_of_stock']
      del product['created_at']
      del product['updated_at']
      del product['description']
      del product['category_id']
      del product['supplier_id']
      del product['sku']
      
    return products
  
    # print(movements)
            
    # pro = pd.DataFrame(products)    

    # print("*"*100)
    # mov = pd.DataFrame(mouvements)

    
    # frames = [pro,mov]
    # principal = pd.concat(frames)
    # print(type(principal))
    
    # principal.to_csv("testpandas.csv")

    # for product in products:
        # data.append({
        #     "ID" : product['id'],
        #     "Nom" : product['name'],
        #     "Prix d'Achat" : product['cost'],
        #     "Prix de Vente" : product['price'],
        #     "Quantité" : product['quantity'],
        #     "Entrée en Stock" : product['movements'][num]['entry_stock'],
        #     "Sortie de Stock" : product['movements'][num]['out_of_stock'],
        #     "Date du mouvement" : product['movements'][num]['date'],
        #     }) 
    # return data
    
    
  # Methode pour afficher le produit le plus vendu et le moins vendu
  def more_less_sold_products(self):
    products = self.stock_inventory_report()
    top_sold = max(products, key=lambda x : (x['price'] * x['out']))
    less_sold = min(products, key=lambda x : (x['price'] * x['out']))
    top_sold['total_sold'] = top_sold['price'] * top_sold['out']
    less_sold['total_sold'] = less_sold['price'] * less_sold['out']
    return [top_sold, less_sold]
  

  # Methode pour afficher la valorisation du stock et la marge beneficiere
  def valuation_of_stocks(self):
    products = self.stock_service.stock_valuation()
    total_stock = 0
    for product in products:
      total_stock += (product['quantité'] * product['prix'])
    
    return [{"Valeur du stock total (fcfa)" : total_stock}]
  
  # Methode pour exporter des rapports en format JSON/CSV
  def export_report(self):
    exit  = False
    print('='*100)
    print("Que voulez-vous exporter en un fichier CSV ? :")
    print("\n1. Rapport d'inventaire du stock")
    print("2. Produit le plus/moins vendu")
    print("3. Valorisation de stock total\n")
    while True:
      reponse = input("Veuillez choisir entre 1, 2 ou 3 : ")
      if reponse not in ['1', '2', '3', 'n', 'N']:
        print("Erreur : choix invalide, choississez entre 1, 2 ou 3 !")
        print("Ou tapez n pour quitter !\n")
      elif reponse.lower() == 'n':
        exit = True
        break
      else:
        break
    if reponse == '1':
      inventory_report = self.stock_inventory_report()
      try:
        inventory = pd.DataFrame(inventory_report) 
        inventory.to_csv(INVENTORY_REPORT_FILE_PATH, index=False, encoding="utf-8")
        print("Le fichier de rapport d'inventaire a été crée avec succès.")
      except Exception as e:
        print(f"Une erreur est survenue lors de la création du fichier CSV : {e.__class__}")
    elif reponse == '2':
      inventory_report = self.more_less_sold_products()
      try:
        inventory = pd.DataFrame(inventory_report) 
        inventory.to_csv(MORE_LESS_SOLD_PRODUCT_FILE_PATH, index=False, encoding="utf-8")
        print("Le fichier de rapport du produit le plus/moins en vendu a été crée avec succès.")
      except Exception as e:
        print(f"Une erreur est survenue lors de la création du fichier CSV : {e.__class__}")
    elif reponse == '3':
      inventory_report = self.valuation_of_stocks()
      try:
        inventory = pd.DataFrame(inventory_report) 
        inventory.to_csv(VALUATION_OF_STOCKS_FILE_PATH, index=False, encoding="utf-8")
        print("Le fichier de rapport de la valorisation du stock a été crée avec succès.")
      except Exception as e:
        print(f"Une erreur est survenue lors de la création du fichier CSV : {e.__class__}")
    elif exit:
      return None  

    