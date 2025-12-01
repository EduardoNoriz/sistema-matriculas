import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.detector import DetectorOCRSpace

def main():
    print("DETECTOR DE MATRICULAS CON OCR.SPACE")
    print("=" * 50)
    print("Este sistema usa OCR.SPACE API para detectar texto")
    print("en imagenes. Es mucho mas preciso que Tesseract.")
    print("=" * 50)
    
    input_dir = "images/input"
    if not os.path.exists(input_dir):
        os.makedirs(input_dir)
        print(f"Creada carpeta: {input_dir}")
        print("Por favor, coloca tu imagen en esta carpeta")
        print(f"Ruta: {os.path.abspath(input_dir)}")
        input("Presiona Enter despues de colocar tu imagen...")
    
    imagenes = [f for f in os.listdir(input_dir) 
               if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not imagenes:
        print("No hay imagenes en la carpeta")
        print(f"Por favor, coloca tu imagen en: {os.path.abspath(input_dir)}")
        input("Presiona Enter para salir...")
        return
    
    print(f"Imagen encontrada: {imagenes[0]}")
    
    detector = DetectorOCRSpace()
    
    ruta_imagen = os.path.join(input_dir, imagenes[0])
    
    print(f"Iniciando analisis de '{imagenes[0]}'...")
    print("Esto puede tomar unos segundos...")
    
    resultados = detector.procesar_imagen(ruta_imagen)
    
    print(f"\n" + "="*50)
    print("RESULTADO FINAL")
    print("="*50)
    
    if resultados:
        print("MATRICULA DETECTADA!")
        for i, resultado in enumerate(resultados, 1):
            print(f"\n   {i}. {resultado['matricula']}")
            print(f"      Detectado de: '{resultado['texto_original']}'")
    else:
        print("No se detecto ninguna matricula")
        print("Prueba con:")
        print("   - Una imagen mas clara de la matricula")
        print("   - Asegurate de que el texto sea legible")
        print("   - Buena iluminacion y enfoque")
    
    input("\nPresiona Enter para salir...")

if __name__ == "__main__":
    main()