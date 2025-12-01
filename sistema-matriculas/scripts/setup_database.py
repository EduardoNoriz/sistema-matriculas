#!/usr/bin/env python3
"""
Script para poblar la base de datos con datos de prueba
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import (
    inicializar_bd, obtener_session, 
    CRUDPropietario, CRUDVehiculo, CRUDDeteccion
)

def crear_datos_prueba():
    """Crear datos de prueba en la base de datos"""
    session = obtener_session()
    
    try:
        # Datos de propietarios de prueba
        propietarios_prueba = [
            {
                "nombre": "Juan Pérez García",
                "documento_identidad": "12345678A",
                "telefono": "+34 600 111 222",
                "email": "juan.perez@email.com",
                "direccion": "Calle Principal 123, Madrid"
            },
            {
                "nombre": "María López Martínez", 
                "documento_identidad": "87654321B",
                "telefono": "+34 600 333 444",
                "email": "maria.lopez@email.com",
                "direccion": "Avenida Central 456, Barcelona"
            },
            {
                "nombre": "Carlos Rodríguez Sánchez",
                "documento_identidad": "11223344C", 
                "telefono": "+34 600 555 666",
                "email": "carlos.rodriguez@email.com",
                "direccion": "Plaza Mayor 789, Valencia"
            },
            {
                "nombre": "Ana García Fernández",
                "documento_identidad": "44332211D",
                "telefono": "+34 600 777 888", 
                "email": "ana.garcia@email.com",
                "direccion": "Calle Secundaria 321, Sevilla"
            }
        ]
        
        # Datos de vehículos de prueba
        vehiculos_prueba = [
            {
                "propietario_id": 1,
                "matricula": "ABC1234",
                "marca": "Toyota",
                "modelo": "Corolla", 
                "color": "Blanco",
                "año": 2020
            },
            {
                "propietario_id": 1,
                "matricula": "DEF5678", 
                "marca": "Honda",
                "modelo": "Civic",
                "color": "Negro",
                "año": 2019
            },
            {
                "propietario_id": 2,
                "matricula": "GHI9012",
                "marca": "Ford", 
                "modelo": "Focus",
                "color": "Rojo",
                "año": 2021
            },
            {
                "propietario_id": 3,
                "matricula": "JKL3456",
                "marca": "BMW",
                "modelo": "Serie 3", 
                "color": "Azul",
                "año": 2022
            },
            {
                "propietario_id": 4,
                "matricula": "MNO7890",
                "marca": "Mercedes",
                "modelo": "Clase A", 
                "color": "Gris",
                "año": 2020
            }
        ]
        
        print("📝 Creando datos de prueba...")
        
        # Crear propietarios
        propietarios_creados = []
        for prop_data in propietarios_prueba:
            propietario = CRUDPropietario.crear(session, prop_data)
            propietarios_creados.append(propietario)
            print(f"  Propietario: {propietario.nombre}")
        
        # Crear vehículos
        vehiculos_creados = []
        for veh_data in vehiculos_prueba:
            vehiculo = CRUDVehiculo.crear(session, veh_data)
            vehiculos_creados.append(vehiculo)
            print(f"  Vehículo: {vehiculo.matricula} - {vehiculo.marca} {vehiculo.modelo}")
        
        # Crear algunas detecciones de ejemplo
        detecciones_prueba = [
            {
                "vehiculo_id": 1,
                "matricula_detectada": "ABC1234",
                "confianza": 0.95,
                "imagen_path": "images/input/deteccion_1.jpg",
                "ubicacion": "Entrada Principal",
                "procesado": "exitoso",
                "observaciones": "Detección automática"
            },
            {
                "vehiculo_id": 3,
                "matricula_detectada": "GHI9012", 
                "confianza": 0.87,
                "imagen_path": "images/input/deteccion_2.jpg",
                "ubicacion": "Parking Sur",
                "procesado": "exitoso", 
                "observaciones": "Luz baja, buena detección"
            }
        ]
        
        for det_data in detecciones_prueba:
            deteccion = CRUDDeteccion.crear(session, det_data)
            print(f"  Detección: {deteccion.matricula_detectada} - Confianza: {deteccion.confianza}")
        
        session.commit()
        print(f"\n Datos de prueba creados exitosamente:")
        print(f"   {len(propietarios_creados)} propietarios")
        print(f"   {len(vehiculos_creados)} vehículos") 
        print(f"   {len(detecciones_prueba)} detecciones")
        
    except Exception as e:
        session.rollback()
        print(f" Error creando datos de prueba: {e}")
    finally:
        session.close()

if __name__ == "__main__":
    # Inicializar BD y crear datos de prueba
    if inicializar_bd():
        crear_datos_prueba()
    else:
        print(" No se pudo inicializar la base de datos")