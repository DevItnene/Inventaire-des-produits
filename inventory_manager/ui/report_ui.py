# Importations concernant les rapports et les statistiques
from services.report_service import ReportService

# Importations concernant le formateur
from utils.formatters import tabulate_dict_data

def report_ui():
    report_service = ReportService()

    print('='*20, "Gestion de Stock", '='*20)

    print("\n 1. Rapport d'inventaire de stock")
    print(" 2. Rapport du produit le plus/moins vendu")
    print(" 3. Rapport de valorisation du stock total disponible")
    print(" 4. Exporter des rapports en un fichier CSV")
    print(" 5. Quitter le programme\n")

    while True:
        choix = input("Veuillez choisir entre 1 et 5 : ")
        if choix not in ['1', '2', '3', '4', '5']:
            continue
        else:
            break

    match choix:
        case '1':
            print('\n', '='*10, "Rapport d'inventaire de stock", '='*10)
            
            tabulate_dict_data(report_service.stock_inventory_report())

        case '2':
            print('\n', '='*10, "Rapport du produit le plus/moins vendu", '='*10)

            tabulate_dict_data(report_service.more_less_sold_products())

        case '3':
            print('\n', '='*10, "Rapport de valorisation du stock total disponible", '='*10)

            tabulate_dict_data(report_service.valuation_of_stocks())

        case '4':
            print('\n', '='*10, "Exporter des rapports en un fichier CSV", '='*10)

            report_service.export_report()

        case '5':
            return

