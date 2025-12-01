import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.helpers import (
    obtener_info_vehiculo_por_matricula,
    buscar_propietario_por_documento, 
    obtener_estadisticas_detecciones,
    verificar_matricula_existe,
    contar_detecciones_por_estado,
    obtener_ultimas_detecciones
)

def test_helpers():
    print("Probando funciones de helpers...")
    
    # Test 1: Buscar vehiculo existente
    print("\n1. Buscando vehiculo ABC1234...")
    info_vehiculo = obtener_info_vehiculo_por_matricula("ABC1234")
    if info_vehiculo:
        print("   Encontrado:")
        print(f"      Matricula: {info_vehiculo['vehiculo']['matricula']}")
        print(f"      Propietario: {info_vehiculo['propietario']['nombre']}")
    else:
        print("   No encontrado")
    
    # Test 2: Buscar propietario
    print("\n2. Buscando propietario 12345678A...")
    info_propietario = buscar_propietario_por_documento("12345678A")
    if info_propietario:
        print("   Encontrado:")
        print(f"      Nombre: {info_propietario['nombre']}")
        print(f"      Vehiculos: {len(info_propietario['vehiculos'])}")
    else:
        print("   No encontrado")
    
    # Test 3: Verificar matricula
    print("\n3. Verificando matriculas...")
    print(f"   ABC1234 existe: {verificar_matricula_existe('ABC1234')}")
    print(f"   XYZ9999 existe: {verificar_matricula_existe('XYZ9999')}")
    
    # Test 4: Estadisticas
    print("\n4. Obteniendo estadisticas...")
    stats = obtener_estadisticas_detecciones()
    for key, value in stats.items():
        print(f"   {key}: {value}")

if __name__ == "__main__":
    test_helpers()