Descripción del Proyecto
Sistema automatizado que detecta matrículas vehiculares en imágenes, las procesa mediante reconocimiento óptico de caracteres (OCR) y las vincula con información de propietarios en una base de datos. Diseñado específicamente para controlar el uso indebido de espacios de estacionamiento preferencial para personas con discapacidad.

Características Principales
Detección automática de matrículas en imágenes

Reconocimiento preciso mediante OCR.SPACE API

Base de datos relacional con información de propietarios y vehículos

Sistema de vinculación que identifica vehículos autorizados

Interfaz de gestión para administración de datos

Procesamiento en tiempo real con resultados inmediatos

sistema-matriculas/
├── src/
│ ├── **init**.py
│ ├── config.py # Configuraciones del sistema
│ ├── database.py # Modelos y conexión a BD
│ ├── detector_ocrspace.py # Detector principal con OCR.SPACE
│ ├── vinculador_corregido.py # Sistema de vinculación
│ └── utils/
│ └── helpers.py # Funciones auxiliares
├── images/
│ └── input/ # Imagenes para procesar
├── scripts/
│ └── setup_database.py # Datos de prueba
├── agregar_datos.py # Gestor de base de datos
├── verificar_bd.py # Verificador del sistema
├── sistema_completo.py # Sistema principal
├── requirements.txt # Dependencias
└── README.md # Este archivo

Requisitos del Sistema
Software Requerido
Python 3.11 o superior

Conda o venv para entorno virtual

SQLite3 (incluido en Python)

Dependencias de Python

opencv-python==4.8.1.78
pytesseract==0.3.10
numpy==1.24.3
pillow==10.0.0
sqlalchemy==2.0.21
python-dateutil==2.8.2
requests==2.31.0

# Crear carpeta del proyecto

mkdir sistema-matriculas
cd sistema-matriculas

# Crear entorno virtual

conda create -n sistema-matriculas python=3.11
conda activate sistema-matriculas

# Instalar dependencias

pip install opencv-python pytesseract numpy pillow sqlalchemy python-dateutil requests

# Estructurar carpetas

mkdir -p src utils images/input images/output tests scripts
