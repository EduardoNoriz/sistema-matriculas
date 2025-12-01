import os
from pathlib import Path

# Configuración de la base de datos
BASE_DIR = Path(__file__).parent.parent
DATABASE_URL = f"sqlite:///{BASE_DIR / 'data' / 'database.db'}"
DATABASE_PATH = BASE_DIR / "data" / "database.db"

# Configuración del detector
CONFIANZA_MINIMA = 0.7
AREA_MINIMA_MATRICULA = 1000

# Rutas
IMAGES_INPUT_PATH = BASE_DIR / "images" / "input"
IMAGES_OUTPUT_PATH = BASE_DIR / "images" / "output"
MODELS_PATH = BASE_DIR / "data" / "models"

# Crear directorios necesarios
IMAGES_INPUT_PATH.mkdir(parents=True, exist_ok=True)
IMAGES_OUTPUT_PATH.mkdir(parents=True, exist_ok=True)
MODELS_PATH.mkdir(parents=True, exist_ok=True)
(DATA_DIR := BASE_DIR / "data").mkdir(parents=True, exist_ok=True)