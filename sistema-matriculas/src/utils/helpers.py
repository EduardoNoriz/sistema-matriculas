from sqlalchemy.orm import Session
from sqlalchemy import func  # ✅ Importar func desde sqlalchemy
from src.database import obtener_session, Vehiculo, Propietario, Deteccion

def obtener_info_vehiculo_por_matricula(matricula: str) -> dict:
    """
    Obtiene información completa del vehículo y propietario por matrícula
    """
    session = obtener_session()
    try:
        vehiculo = session.query(Vehiculo).filter(Vehiculo.matricula == matricula).first()
        
        if not vehiculo:
            return None
        
        return {
            "vehiculo": {
                "id": vehiculo.id,
                "matricula": vehiculo.matricula,
                "marca": vehiculo.marca,
                "modelo": vehiculo.modelo,
                "color": vehiculo.color,
                "año": vehiculo.año,
                "fecha_registro": vehiculo.fecha_registro.isoformat() if vehiculo.fecha_registro else None
            },
            "propietario": {
                "id": vehiculo.propietario.id,
                "nombre": vehiculo.propietario.nombre,
                "documento": vehiculo.propietario.documento_identidad,
                "telefono": vehiculo.propietario.telefono,
                "email": vehiculo.propietario.email,
                "direccion": vehiculo.propietario.direccion
            }
        }
    except Exception as e:
        print(f"Error buscando vehículo {matricula}: {e}")
        return None
    finally:
        session.close()

def buscar_propietario_por_documento(documento: str) -> dict:
    """
    Busca un propietario por documento de identidad
    """
    session = obtener_session()
    try:
        propietario = session.query(Propietario).filter(
            Propietario.documento_identidad == documento
        ).first()
        
        if not propietario:
            return None
            
        return {
            "id": propietario.id,
            "nombre": propietario.nombre,
            "documento": propietario.documento_identidad,
            "telefono": propietario.telefono,
            "email": propietario.email,
            "direccion": propietario.direccion,
            "fecha_registro": propietario.fecha_registro.isoformat() if propietario.fecha_registro else None,
            "vehiculos": [
                {
                    "matricula": v.matricula,
                    "marca": v.marca,
                    "modelo": v.modelo,
                    "color": v.color
                } for v in propietario.vehiculos
            ]
        }
    except Exception as e:
        print(f"Error buscando propietario {documento}: {e}")
        return None
    finally:
        session.close()

def obtener_estadisticas_detecciones() -> dict:
    """
    Obtiene estadísticas de las detecciones
    """
    session = obtener_session()
    try:
        # Usar func de sqlalchemy, no Session.func
        total_detecciones = session.query(Deteccion).count()
        detecciones_exitosas = session.query(Deteccion).filter(
            Deteccion.procesado == 'exitoso'
        ).count()
        detecciones_fallidas = session.query(Deteccion).filter(
            Deteccion.procesado == 'fallido'
        ).count()
        
        # Confianza promedio - CORREGIDO
        confianza_promedio_result = session.query(func.avg(Deteccion.confianza)).scalar()
        confianza_promedio = float(confianza_promedio_result) if confianza_promedio_result else 0
        
        return {
            "total_detecciones": total_detecciones,
            "detecciones_exitosas": detecciones_exitosas,
            "detecciones_fallidas": detecciones_fallidas,
            "confianza_promedio": round(confianza_promedio, 2),
            "tasa_exito": round((detecciones_exitosas / total_detecciones * 100) if total_detecciones > 0 else 0, 2)
        }
    except Exception as e:
        print(f"Error obteniendo estadísticas: {e}")
        return {}
    finally:
        session.close()

def contar_detecciones_por_estado() -> dict:
    """
    Cuenta las detecciones por estado de procesamiento - CORREGIDO
    """
    session = obtener_session()
    try:
        resultados = session.query(
            Deteccion.procesado,
            func.count(Deteccion.id)
        ).group_by(Deteccion.procesado).all()
        
        return {estado: cantidad for estado, cantidad in resultados}
    except Exception as e:
        print(f"Error contando detecciones por estado: {e}")
        return {}
    finally:
        session.close()

def verificar_matricula_existe(matricula: str) -> bool:
    """
    Verifica si una matrícula existe en la base de datos
    """
    session = obtener_session()
    try:
        vehiculo = session.query(Vehiculo).filter(Vehiculo.matricula == matricula).first()
        return vehiculo is not None
    finally:
        session.close()

def obtener_ultimas_detecciones(limite: int = 5) -> list:
    """
    Obtiene las últimas detecciones
    """
    session = obtener_session()
    try:
        detecciones = session.query(Deteccion).order_by(Deteccion.timestamp.desc()).limit(limite).all()
        
        return [
            {
                "id": det.id,
                "matricula": det.matricula_detectada,
                "confianza": det.confianza,
                "timestamp": det.timestamp.isoformat() if det.timestamp else None,
                "ubicacion": det.ubicacion,
                "procesado": det.procesado,
                "vehiculo_encontrado": det.vehiculo_id is not None
            }
            for det in detecciones
        ]
    except Exception as e:
        print(f"Error obteniendo últimas detecciones: {e}")
        return []
    finally:
        session.close()

if __name__ == "__main__":
    # Pruebas de las funciones
    print("🧪 Probando funciones de helpers...")
    
    # Probar búsqueda de vehículo
    info = obtener_info_vehiculo_por_matricula("ABC1234")
    if info:
        print("✅ Vehículo encontrado:")
        print(f"   Matrícula: {info['vehiculo']['matricula']}")
        print(f"   Propietario: {info['propietario']['nombre']}")
    else:
        print("❌ Vehículo no encontrado")
    
    # Probar estadísticas
    stats = obtener_estadisticas_detecciones()
    print(f"📊 Estadísticas: {stats}")
    
    # Probar detecciones por estado
    por_estado = contar_detecciones_por_estado()
    print(f"📈 Detecciones por estado: {por_estado}")
    
    # Probar últimas detecciones
    ultimas = obtener_ultimas_detecciones(3)
    print(f"🕒 Últimas detecciones: {len(ultimas)}")