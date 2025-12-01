import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.detector_ocrspace import DetectorOCRSpace
from src.database import obtener_session, Vehiculo

def sistema_completo_simple():
    print("SISTEMA COMPLETO DE DETECCION Y VINCULACION")
    print("=" * 60)
    
    # 1. Verificar imágenes
    input_dir = "images/input"
    if not os.path.exists(input_dir):
        print(f"Creando carpeta: {input_dir}")
        os.makedirs(input_dir)
        print(f"Por favor, coloca tu imagen en: {os.path.abspath(input_dir)}")
        return
    
    imagenes = [f for f in os.listdir(input_dir) 
               if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not imagenes:
        print("No hay imágenes en la carpeta input/")
        return
    
    print(f"Imágenes encontradas: {len(imagenes)}")
    for img in imagenes:
        print(f"  - {img}")
    
    # 2. Inicializar detector
    detector = DetectorOCRSpace()
    
    # 3. Conectar a base de datos
    session = obtener_session()
    
    # 4. Procesar cada imagen
    print("\n" + "="*60)
    print("PROCESANDO IMAGENES Y VINCULANDO...")
    print("="*60)
    
    for imagen in imagenes:
        ruta_imagen = os.path.join(input_dir, imagen)
        
        print(f"\nIMAGEN: {imagen}")
        print("-" * 40)
        
        # Detectar matrículas
        resultados = detector.procesar_imagen(ruta_imagen)
        
        if not resultados:
            print("No se detectaron matrículas")
            continue
        
        # Para cada matrícula detectada
        for deteccion in resultados:
            matricula = deteccion['matricula']
            confianza = deteccion['confianza']
            
            print(f"Matrícula detectada: {matricula} (confianza: {confianza:.2f})")
            
            # Buscar en base de datos
            vehiculo = session.query(Vehiculo).filter(
                Vehiculo.matricula == matricula
            ).first()
            
            if vehiculo:
                print(" VEHÍCULO IDENTIFICADO EN BASE DE DATOS")
                print(f"   Matrícula: {vehiculo.matricula}")
                print(f"   Marca/Modelo: {vehiculo.marca} {vehiculo.modelo}")
                print(f"   Color: {vehiculo.color}")
                print(f"   Año: {vehiculo.año}")
                print(f"   Propietario: {vehiculo.propietario.nombre}")
                print(f"   Documento: {vehiculo.propietario.documento_identidad}")
                print(f"   Teléfono: {vehiculo.propietario.telefono or 'No registrado'}")
            else:
                print("  VEHÍCULO NO REGISTRADO")
                print(f"   La matrícula {matricula} no está en la base de datos")
                print("   Puedes agregarla usando: python agregar_datos.py")
        
        print()
    
    session.close()
    
    # 5. Mostrar estadísticas
    print("="*60)
    print("RESUMEN DEL PROCESAMIENTO")
    print("="*60)
    
    # Contar vehículos en la base de datos
    session = obtener_session()
    total_vehiculos = session.query(Vehiculo).count()
    
    print(f"Total vehículos en base de datos: {total_vehiculos}")
    
    if total_vehiculos > 0:
        print("\nVehículos registrados:")
        vehiculos = session.query(Vehiculo).all()
        for veh in vehiculos:
            print(f"  - {veh.matricula}: {veh.marca} {veh.modelo}")
    
    session.close()
    
    print("\nSistema ejecutado exitosamente")
    input("\nPresiona Enter para salir...")

if __name__ == "__main__":
    sistema_completo_simple()