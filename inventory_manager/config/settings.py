import os
from pathlib import Path

# Chemin absolu vers le repertoire du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Chemin vers le fichier inventory.json
DATA_FILE_PATH = BASE_DIR / "data" / "inventory.json"
HISTORY_FILE_PATH = BASE_DIR / "data" / "stock_history.json"
INVENTORY_REPORT_FILE_PATH = BASE_DIR / "data" / "inventory_stock_report.csv"
MORE_LESS_SOLD_PRODUCT_FILE_PATH = BASE_DIR / "data" / "more_less_sold_product_report.csv"
VALUATION_OF_STOCKS_FILE_PATH = BASE_DIR / "data" / "valuation_of_stocks_report.csv"

