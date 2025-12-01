import requests
import re
import os
import json
from src.config import IMAGES_INPUT_PATH, IMAGES_OUTPUT_PATH

class DetectorOCRSpace:
    def __init__(self, api_key='K89947296388957'):
        self.api_key = api_key
        self.url = 'https://api.ocr.space/parse/image'
        print(f"Inicializando OCR.SPACE con API key: {self.api_key}")
    
    def detectar_texto_ocrspace(self, ruta_imagen):
        if not os.path.exists(ruta_imagen):
            print(f"Archivo no encontrado: {ruta_imagen}")
            return []
        
        print("Enviando imagen a OCR.SPACE...")
        
        try:
            with open(ruta_imagen, 'rb') as image_file:
                response = requests.post(
                    self.url,
                    files={'image': image_file},
                    data={
                        'apikey': self.api_key,
                        'language': 'eng',
                        'isOverlayRequired': False,
                        'OCREngine': 2
                    },
                    timeout=30
                )
            
            print(f"Respuesta recibida. Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                
                if result.get('IsErroredOnProcessing', False):
                    error_msg = result.get('ErrorMessage', 'Error desconocido')
                    print(f"Error OCR.SPACE: {error_msg}")
                    return []
                
                textos = []
                if 'ParsedResults' in result:
                    for parsed_result in result['ParsedResults']:
                        texto = parsed_result.get('ParsedText', '').strip()
                        if texto:
                            textos.append(texto)
                            print(f"Texto extraído: {len(texto)} caracteres")
                
                return textos
            else:
                print(f"Error HTTP: {response.status_code}")
                print(f"Respuesta: {response.text}")
                return []
                
        except requests.exceptions.Timeout:
            print("Timeout: La solicitud tardó demasiado")
            return []
        except Exception as e:
            print(f"Error con OCR.SPACE: {e}")
            return []
    
    def buscar_matriculas(self, textos):
        matriculas = []
        
        for texto in textos:
            print(f"Analizando texto detectado:")
            print(f"'{texto}'")
            
            lineas = texto.split('\n')
            for linea_num, linea in enumerate(lineas, 1):
                linea_limpia = linea.strip()
                if len(linea_limpia) >= 4:
                    print(f"Linea {linea_num}: '{linea_limpia}'")
                    
                    matricula = self._extraer_matricula(linea_limpia)
                    if matricula:
                        matriculas.append({
                            'matricula': matricula,
                            'texto_original': linea_limpia,
                            'confianza': 0.85,
                            'fuente': 'ocrspace',
                            'linea': linea_num
                        })
                        print(f"MATRICULA ENCONTRADA: {matricula}")
        
        return matriculas
    
    def _extraer_matricula(self, texto):
        texto_upper = texto.upper().strip()
        
        print(f"Buscando patrones en: '{texto_upper}'")
        
        patrones = [
            r'[A-Z]{2,4}[-]?\d{2,4}[-]?[A-Z]{0,2}',
            r'[A-Z]{2,4}\d{2,4}[A-Z]{0,2}',
            r'[A-Z]{1,4}[-]?\d{1,4}[-]?[A-Z]{0,3}',
            r'[A-Z]+\d+[A-Z]*',
            r'\d+[A-Z]+[A-Z\d]*',
        ]
        
        for i, patron in enumerate(patrones, 1):
            coincidencias = re.findall(patron, texto_upper)
            if coincidencias:
                print(f"Patron {i} coincidio: {coincidencias}")
            
            for match in coincidencias:
                limpio = re.sub(r'[^A-Z0-9]', '', match)
                
                if 5 <= len(limpio) <= 9:
                    letras = sum(1 for c in limpio if c.isalpha())
                    numeros = sum(1 for c in limpio if c.isdigit())
                    
                    print(f"Texto limpio: '{limpio}' (letras: {letras}, numeros: {numeros})")
                    
                    if letras >= 1 and numeros >= 2:
                        print(f"VALIDO: '{match}' -> {limpio}")
                        return match
                else:
                    print(f"Longitud invalida: {len(limpio)} caracteres")
        
        return None
    
    def procesar_imagen(self, ruta_imagen):
        print(f"\n" + "="*60)
        print(f"INICIANDO ANALISIS: {os.path.basename(ruta_imagen)}")
        print("="*60)
        
        if not os.path.exists(ruta_imagen):
            print(f"ERROR: No se encuentra el archivo {ruta_imagen}")
            return []
        
        textos = self.detectar_texto_ocrspace(ruta_imagen)
        
        if not textos:
            print("No se detecto texto en la imagen")
            print("Posibles causas:")
            print("   - La imagen es de baja calidad")
            print("   - El texto esta muy pequeño o borroso")
            print("   - Problemas de conexion a internet")
            print("   - Limite de API excedido")
            return []
        
        print(f"Textos detectados: {len(textos)}")
        
        matriculas = self.buscar_matriculas(textos)
        
        return matriculas

def probar_ocrspace_detallado():
    detector = DetectorOCRSpace()
    
    input_dir = IMAGES_INPUT_PATH
    if not os.path.exists(input_dir):
        print(f"Creando carpeta: {input_dir}")
        os.makedirs(input_dir)
        print("Por favor, coloca tu imagen en la carpeta y ejecuta de nuevo")
        return
    
    imagenes = [f for f in os.listdir(input_dir) 
               if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.gif'))]
    
    if not imagenes:
        print("No hay imagenes en la carpeta input/")
        print(f"Coloca tu imagen en: {os.path.abspath(input_dir)}")
        return
    
    print(f"Imagenes encontradas: {len(imagenes)}")
    for img in imagenes:
        print(f"   - {img}")
    
    for imagen in imagenes:
        ruta_imagen = os.path.join(input_dir, imagen)
        
        print(f"\n" + "="*70)
        print(f"PROCESANDO IMAGEN: {imagen}")
        print("="*70)
        
        resultados = detector.procesar_imagen(ruta_imagen)
        
        if resultados:
            print(f"ANALISIS EXITOSO!")
            print(f"Se encontraron {len(resultados)} matricula(s):")
            
            for i, resultado in enumerate(resultados, 1):
                print(f"\n   {i}. MATRICULA: {resultado['matricula']}")
                print(f"      Confianza: {resultado['confianza']:.2f}")
                print(f"      Texto original: '{resultado['texto_original']}'")
                print(f"      Linea: {resultado['linea']}")
                print(f"      Fuente: {resultado['fuente']}")
        else:
            print(f"No se encontraron matriculas en la imagen")
            print("Sugerencias:")
            print("   - Asegurate de que la matricula sea legible")
            print("   - Prueba con una imagen de mejor calidad")
            print("   - Verifica que la matricula este bien iluminada")
    
    print(f"\n" + "="*70)
    print("ANALISIS COMPLETADO")
    print("="*70)

if __name__ == "__main__":
    probar_ocrspace_detallado()