import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.vinculador import SistemaVinculacionCorregido
from src.database import inicializar_bd
from src.database import Base, engine

def inicializar_base_datos():
    """Inicializa la base de datos de forma segura"""
    try:
        Base.metadata.create_all(bind=engine)
        print("Base de datos inicializada correctamente")
        return True
    except Exception as e:
        print(f"Error inicializando base de datos: {e}")
        return False

def main():
    print("SISTEMA COMPLETO DE DETECCION Y VINCULACION")
    print("=" * 60)
    
    # 1. Inicializar base de datos
    print("1. INICIALIZANDO BASE DE DATOS...")
    if inicializar_base_datos():
        print("   OK")
    else:
        print("   Error")
        return
    
    # 2. Inicializar sistema
    print("2. INICIALIZANDO SISTEMA...")
    sistema = SistemaVinculacionCorregido()
    print("   OK")
    
    # 3. Buscar imágenes
    print("3. BUSCANDO IMAGENES...")
    input_dir = "images/input"
    
    if not os.path.exists(input_dir):
        os.makedirs(input_dir)
        print(f"   Creada carpeta: {input_dir}")
        print("   Por favor, coloca imagenes y ejecuta de nuevo")
        return
    
    imagenes = [f for f in os.listdir(input_dir) 
               if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not imagenes:
        print("   No hay imagenes")
        return
    
    print(f"   Encontradas: {len(imagenes)} imagenes")
    
    # 4. Procesar cada imagen
    print("4. PROCESANDO IMAGENES...")
    print("=" * 60)
    
    for imagen in imagenes:
        ruta_imagen = os.path.join(input_dir, imagen)
        
        print(f"IMAGEN: {imagen}")
        print("-" * 40)
        
        resultados = sistema.procesar_imagen_y_vincular(
            ruta_imagen, 
            ubicacion="Entrada Principal"
        )
        
        # Resultados
        if resultados:
            for resultado in resultados:
                if resultado['vehiculo_encontrado']:
                    print(f"VEHICULO IDENTIFICADO:")
                    print(f"   Matricula: {resultado['matricula']}")
                    print(f"   Propietario: {resultado['info_propietario']['nombre']}")
                else:
                    print(f"VEHICULO NO REGISTRADO:")
                    print(f"   Matricula: {resultado['matricula']}")
        else:
            print("No se detectaron matrículas")
        
        print()
    
    # 5. Estadísticas finales
    print("5. ESTADISTICAS FINALES")
    print("=" * 60)
    
    try:
        stats = sistema.obtener_estadisticas()
        
        if stats:
            print(f"Total de detecciones: {stats.get('total_detecciones', 0)}")
            print(f"Detecciones exitosas: {stats.get('detecciones_exitosas', 0)}")
            print(f"Detecciones no registradas: {stats.get('detecciones_no_registradas', 0)}")
            
            tasa_exito = stats.get('tasa_exito', 0)
            print(f"Tasa de éxito: {tasa_exito:.2f}%")
        else:
            print("No hay estadísticas disponibles")
    
    except Exception as e:
        print(f"Error obteniendo estadísticas: {e}")
    
    print("Sistema completado")
    input("\nPresiona Enter para salir...")

if __name__ == "__main__":
    main()