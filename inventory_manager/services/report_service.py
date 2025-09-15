from services.data_manager import DataManager
from services.stock_service import StockService
from utils.formatters import tabulate_dict_data
import pandas as pd

class ReportService:
    
    def __init__(self):
      self.data_manager = DataManager()
      self.stock_service = StockService()
      self.all_data_entities = self.data_manager.get_all_entities()
      self.stock_movements = self.stock_service.stock_history()
      
      
    def stock_inventory_report(self):
        data = []
        products = self.all_data_entities['products']
        mouvements = self.stock_movements
        # for product in products:
        #     product['movements'] = []
        
        # stocks_movements = self.stock_movements
        # for product in products:
        #     for stock_mvmt in stocks_movements:
        #         if product['name'] == stock_mvmt['produit']:
        #             product['movements'].append(stock_mvmt)
                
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

    