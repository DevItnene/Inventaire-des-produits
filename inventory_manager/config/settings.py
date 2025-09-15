import os
from pathlib import Path

# Chemin absolu vers le repertoire du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Chemin vers le fichier inventory.json
DATA_FILE_PATH = BASE_DIR / "data" / "inventory.json"
HISTORY_FILE_PATH = BASE_DIR / "data" / "stock_history.json"

