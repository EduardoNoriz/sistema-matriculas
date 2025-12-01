import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import obtener_session, Propietario, Vehiculo

def agregar_propietario_y_vehiculo():
    """Agrega un propietario y su vehículo manualmente"""
    session = obtener_session()
    
    try:
        print("AGREGAR NUEVO PROPIETARIO Y VEHICULO")
        print("=" * 40)
        
        # Datos del propietario
        print("\nDATOS DEL PROPIETARIO:")
        nombre = input("Nombre completo: ").strip()
        documento = input("Documento de identidad: ").strip()
        telefono = input("Teléfono (opcional): ").strip() or None
        email = input("Email (opcional): ").strip() or None
        direccion = input("Dirección (opcional): ").strip() or None
        
        # Verificar si el propietario ya existe
        prop_existente = session.query(Propietario).filter(
            Propietario.documento_identidad == documento
        ).first()
        
        if prop_existente:
            print(f"\nEl propietario con documento {documento} ya existe:")
            print(f"Nombre: {prop_existente.nombre}")
            usar_existente = input("¿Usar este propietario? (s/n): ").strip().lower()
            
            if usar_existente == 's':
                propietario = prop_existente
            else:
                return
        else:
            # Crear nuevo propietario
            propietario = Propietario(
                nombre=nombre,
                documento_identidad=documento,
                telefono=telefono,
                email=email,
                direccion=direccion
            )
            session.add(propietario)
            session.flush()  # Obtener el ID sin commit
            print(f"Propietario creado con ID: {propietario.id}")
        
        # Datos del vehículo
        print("\nDATOS DEL VEHICULO:")
        matricula = input("Matrícula: ").strip().upper()
        
        # Verificar si la matrícula ya existe
        veh_existente = session.query(Vehiculo).filter(
            Vehiculo.matricula == matricula
        ).first()
        
        if veh_existente:
            print(f"\nLa matrícula {matricula} ya está registrada:")
            print(f"Propietario: {veh_existente.propietario.nombre}")
            print(f"Marca: {veh_existente.marca}")
            agregar_otro = input("¿Agregar otro vehículo? (s/n): ").strip().lower()
            if agregar_otro == 'n':
                return
        
        marca = input("Marca (opcional): ").strip() or None
        modelo = input("Modelo (opcional): ").strip() or None
        color = input("Color (opcional): ").strip() or None
        año_str = input("Año (opcional): ").strip()
        año = int(año_str) if año_str and año_str.isdigit() else None
        
        # Crear vehículo
        vehiculo = Vehiculo(
            propietario_id=propietario.id,
            matricula=matricula,
            marca=marca,
            modelo=modelo,
            color=color,
            año=año
        )
        session.add(vehiculo)
        
        # Confirmar cambios
        session.commit()
        
        print(f"\nREGISTRO EXITOSO:")
        print(f"Propietario: {propietario.nombre}")
        print(f"Documento: {propietario.documento_identidad}")
        print(f"Vehiculo: {vehiculo.matricula}")
        print(f"Marca/Modelo: {vehiculo.marca} {vehiculo.modelo}")
        
    except Exception as e:
        session.rollback()
        print(f"Error: {e}")
    
    finally:
        session.close()

def agregar_matricula_vku491():
    """Agrega específicamente la matrícula VKU-491-D"""
    session = obtener_session()
    
    try:
        print("AGREGANDO MATRICULA VKU-491-D")
        print("-" * 30)
        
        # Crear propietario
        propietario = Propietario(
            nombre="Ejemplo Propietario VKU",
            documento_identidad="VKU999999",
            telefono="+1234567890",
            email="vku@ejemplo.com",
            direccion="Dirección de ejemplo"
        )
        session.add(propietario)
        session.flush()
        
        # Crear vehículo con matrícula VKU-491-D
        vehiculo = Vehiculo(
            propietario_id=propietario.id,
            matricula="VKU491D",  # También puedes usar "VKU-491-D"
            marca="Volkswagen",
            modelo="Golf",
            color="Azul",
            año=2020
        )
        session.add(vehiculo)
        
        session.commit()
        
        print("Registro exitoso:")
        print(f"Propietario: {propietario.nombre}")
        print(f"Matrícula: {vehiculo.matricula}")
        print(f"Vehículo: {vehiculo.marca} {vehiculo.modelo}")
        
    except Exception as e:
        session.rollback()
        print(f"Error: {e}")
    
    finally:
        session.close()

def menu_principal():
    """Menú principal para gestionar la base de datos"""
    while True:
        print("\n" + "="*50)
        print("GESTOR DE BASE DE DATOS - MATRICULAS VEHICULARES")
        print("="*50)
        print("1. Agregar nuevo propietario y vehículo")
        print("2. Agregar matrícula VKU-491-D (ejemplo)")
        print("3. Ver todos los propietarios")
        print("4. Ver todos los vehículos")
        print("5. Buscar por matrícula")
        print("6. Salir")
        print("-"*50)
        
        opcion = input("Seleccione una opción (1-6): ").strip()
        
        if opcion == '1':
            agregar_propietario_y_vehiculo()
        
        elif opcion == '2':
            agregar_matricula_vku491()
        
        elif opcion == '3':
            ver_propietarios()
        
        elif opcion == '4':
            ver_vehiculos()
        
        elif opcion == '5':
            buscar_por_matricula()
        
        elif opcion == '6':
            print("Saliendo del sistema...")
            break
        
        else:
            print("Opción no válida")

def ver_propietarios():
    """Muestra todos los propietarios registrados"""
    session = obtener_session()
    
    try:
        propietarios = session.query(Propietario).all()
        
        print("\n" + "="*60)
        print("PROPIETARIOS REGISTRADOS")
        print("="*60)
        
        if not propietarios:
            print("No hay propietarios registrados")
            return
        
        for prop in propietarios:
            print(f"\nID: {prop.id}")
            print(f"Nombre: {prop.nombre}")
            print(f"Documento: {prop.documento_identidad}")
            print(f"Teléfono: {prop.telefono or 'No registrado'}")
            print(f"Email: {prop.email or 'No registrado'}")
            print(f"Vehículos: {len(prop.vehiculos)}")
            
            for veh in prop.vehiculos:
                print(f"  - {veh.matricula} ({veh.marca} {veh.modelo})")
    
    finally:
        session.close()
    
    input("\nPresiona Enter para continuar...")

def ver_vehiculos():
    """Muestra todos los vehículos registrados"""
    session = obtener_session()
    
    try:
        vehiculos = session.query(Vehiculo).all()
        
        print("\n" + "="*60)
        print("VEHICULOS REGISTRADOS")
        print("="*60)
        
        if not vehiculos:
            print("No hay vehículos registrados")
            return
        
        for veh in vehiculos:
            print(f"\nMatrícula: {veh.matricula}")
            print(f"Marca: {veh.marca or 'No especificada'}")
            print(f"Modelo: {veh.modelo or 'No especificado'}")
            print(f"Color: {veh.color or 'No especificado'}")
            print(f"Año: {veh.año or 'No especificado'}")
            print(f"Propietario: {veh.propietario.nombre}")
            print(f"Documento propietario: {veh.propietario.documento_identidad}")
    
    finally:
        session.close()
    
    input("\nPresiona Enter para continuar...")

def buscar_por_matricula():
    """Busca un vehículo por su matrícula"""
    session = obtener_session()
    
    try:
        print("\nBUSCAR POR MATRÍCULA")
        print("-" * 30)
        
        matricula = input("Ingrese la matrícula a buscar: ").strip().upper()
        
        vehiculo = session.query(Vehiculo).filter(
            Vehiculo.matricula == matricula
        ).first()
        
        if vehiculo:
            print(f"\nVEHÍCULO ENCONTRADO:")
            print(f"Matrícula: {vehiculo.matricula}")
            print(f"Marca: {vehiculo.marca}")
            print(f"Modelo: {vehiculo.modelo}")
            print(f"Color: {vehiculo.color}")
            print(f"Año: {vehiculo.año}")
            print(f"\nPROPIETARIO:")
            print(f"Nombre: {vehiculo.propietario.nombre}")
            print(f"Documento: {vehiculo.propietario.documento_identidad}")
            print(f"Teléfono: {vehiculo.propietario.telefono or 'No registrado'}")
            print(f"Email: {vehiculo.propietario.email or 'No registrado'}")
        else:
            print(f"\nNo se encontró ningún vehículo con matrícula: {matricula}")
    
    finally:
        session.close()
    
    input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    menu_principal()