import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.database import obtener_session, Propietario, Vehiculo, Deteccion

def verificar_base_datos():
    session = obtener_session()
    
    try:
        print("=" * 60)
        print("VERIFICACION DE BASE DE DATOS")
        print("=" * 60)
        
        # Contar registros
        num_propietarios = session.query(Propietario).count()
        num_vehiculos = session.query(Vehiculo).count()
        num_detecciones = session.query(Deteccion).count()
        
        print(f"Total propietarios: {num_propietarios}")
        print(f"Total vehículos: {num_vehiculos}")
        print(f"Total detecciones: {num_detecciones}")
        
        # Mostrar propietarios
        if num_propietarios > 0:
            print("\n" + "-" * 60)
            print("PROPIETARIOS REGISTRADOS:")
            print("-" * 60)
            
            propietarios = session.query(Propietario).all()
            for prop in propietarios:
                print(f"\nID: {prop.id}")
                print(f"  Nombre: {prop.nombre}")
                print(f"  Documento: {prop.documento_identidad}")
                print(f"  Teléfono: {prop.telefono or 'No'}")
                print(f"  Email: {prop.email or 'No'}")
                print(f"  Vehículos: {len(prop.vehiculos)}")
                
                for veh in prop.vehiculos:
                    print(f"    - {veh.matricula} ({veh.marca} {veh.modelo})")
        
        # Mostrar vehículos
        if num_vehiculos > 0:
            print("\n" + "-" * 60)
            print("VEHÍCULOS REGISTRADOS:")
            print("-" * 60)
            
            vehiculos = session.query(Vehiculo).all()
            for veh in vehiculos:
                print(f"\nMatrícula: {veh.matricula}")
                print(f"  Marca: {veh.marca or 'No especificada'}")
                print(f"  Modelo: {veh.modelo or 'No especificado'}")
                print(f"  Color: {veh.color or 'No especificado'}")
                print(f"  Año: {veh.año or 'No especificado'}")
                print(f"  Propietario: {veh.propietario.nombre}")
        
        # Mostrar detecciones recientes
        if num_detecciones > 0:
            print("\n" + "-" * 60)
            print("DETECCIONES RECIENTES:")
            print("-" * 60)
            
            detecciones = session.query(Deteccion).order_by(
                Deteccion.timestamp.desc()
            ).limit(5).all()
            
            for det in detecciones:
                print(f"\nID: {det.id}")
                print(f"  Matrícula: {det.matricula_detectada}")
                print(f"  Confianza: {det.confianza:.2f}")
                print(f"  Fecha: {det.timestamp}")
                print(f"  Ubicación: {det.ubicacion or 'No especificada'}")
                print(f"  Estado: {det.procesado}")
                
                if det.vehiculo_id:
                    vehiculo = session.query(Vehiculo).get(det.vehiculo_id)
                    if vehiculo:
                        print(f"  Vehículo vinculado: {vehiculo.matricula}")
        
        print("\n" + "=" * 60)
        print("VERIFICACION COMPLETADA")
        print("=" * 60)
        
    finally:
        session.close()

if __name__ == "__main__":
    verificar_base_datos()
    input("\nPresiona Enter para salir...")