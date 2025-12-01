import cv2
import numpy as np
import os
from src.config import IMAGES_INPUT_PATH

def crear_imagen_prueba():
    """
    Crea una imagen de prueba con una matrícula simulada
    """
    # Crear imagen negra
    imagen = np.ones((400, 600, 3), dtype=np.uint8) * 255  # Fondo blanco
    
    # Simular un coche simple
    cv2.rectangle(imagen, (50, 150), (550, 300), (200, 200, 200), -1)  # Coche
    cv2.rectangle(imagen, (100, 100), (500, 150), (150, 150, 150), -1)  # Ventana
    
    # Crear matrícula
    cv2.rectangle(imagen, (200, 320), (400, 370), (255, 255, 255), -1)  # Fondo blanco
    cv2.rectangle(imagen, (200, 320), (400, 370), (0, 0, 0), 2)  # Borde negro
    
    # Texto de la matrícula
    texto = "ABC1234"
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(imagen, texto, (220, 350), font, 0.8, (0, 0, 0), 2)
    
    # Guardar imagen
    ruta_guardado = os.path.join(IMAGES_INPUT_PATH, "coche_ejemplo.jpg")
    cv2.imwrite(ruta_guardado, imagen)
    print(f"Imagen de prueba creada: {ruta_guardado}")
    
    return ruta_guardado

if __name__ == "__main__":
    crear_imagen_prueba()