# test_database.py
from src.database import obtener_session, CRUDVehiculo, CRUDPropietario

def test_database():
    session = obtener_session()
    
    # Verificar propietarios
    propietarios = CRUDPropietario.obtener_todos(session)
    print(f" Propietarios en BD: {len(propietarios)}")
    
    # Verificar vehículos  
    vehiculos = CRUDVehiculo.obtener_todos(session)
    print(f" Vehículos en BD: {len(vehiculos)}")
    
    # Buscar vehículo específico
    vehiculo = CRUDVehiculo.obtener_por_matricula(session, "ABC1234")
    if vehiculo:
        print(f" Vehículo encontrado: {vehiculo.matricula} - {vehiculo.propietario.nombre}")
    
    session.close()

if __name__ == "__main__":
    test_database()