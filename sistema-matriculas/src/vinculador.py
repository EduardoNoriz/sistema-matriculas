from src.database import obtener_session, Vehiculo, Deteccion
from src.detector_ocrspace import DetectorOCRSpace
import os
from datetime import datetime
from sqlalchemy import func

class SistemaVinculacionCorregido:
    def __init__(self):
        self.detector = DetectorOCRSpace()
    
    def procesar_imagen_y_vincular(self, ruta_imagen, ubicacion="Desconocida"):
        print(f"Procesando imagen: {os.path.basename(ruta_imagen)}")
        print(f"Ubicacion: {ubicacion}")
        print("-" * 50)
        
        # 1. Detectar matrículas en la imagen
        resultados_deteccion = self.detector.procesar_imagen(ruta_imagen)
        
        if not resultados_deteccion:
            print("No se detectaron matrículas en la imagen")
            return []
        
        print(f"Matriculas detectadas: {len(resultados_deteccion)}")
        
        # 2. Para cada matrícula detectada, buscar en la base de datos
        resultados_vinculados = []
        session = obtener_session()
        
        try:
            for deteccion in resultados_deteccion:
                matricula = deteccion['matricula']
                confianza = deteccion['confianza']
                texto_original = deteccion['texto_original']
                
                print(f"Buscando matricula en base de datos: {matricula}")
                
                # Buscar vehículo por matrícula
                vehiculo = session.query(Vehiculo).filter(Vehiculo.matricula == matricula).first()
                
                if vehiculo:
                    print("VEHICULO ENCONTRADO EN BASE DE DATOS")
                    print(f"   Matricula: {vehiculo.matricula}")
                    print(f"   Marca: {vehiculo.marca}")
                    print(f"   Modelo: {vehiculo.modelo}")
                    
                    resultado = {
                        'matricula': matricula,
                        'confianza_deteccion': confianza,
                        'vehiculo_encontrado': True,
                        'info_vehiculo': {
                            'id': vehiculo.id,
                            'marca': vehiculo.marca,
                            'modelo': vehiculo.modelo,
                            'color': vehiculo.color,
                            'año': vehiculo.año
                        },
                        'info_propietario': {
                            'nombre': vehiculo.propietario.nombre,
                            'documento': vehiculo.propietario.documento_identidad,
                            'telefono': vehiculo.propietario.telefono
                        }
                    }
                    
                else:
                    print("VEHICULO NO REGISTRADO en base de datos")
                    resultado = {
                        'matricula': matricula,
                        'confianza_deteccion': confianza,
                        'vehiculo_encontrado': False,
                        'info_vehiculo': None,
                        'info_propietario': None
                    }
                
                # 3. Registrar la detección en la base de datos
                datos_deteccion = {
                    'vehiculo_id': vehiculo.id if vehiculo else None,
                    'matricula_detectada': matricula,
                    'confianza': confianza,
                    'imagen_path': ruta_imagen,
                    'ubicacion': ubicacion,
                    'procesado': 'exitoso' if vehiculo else 'no_registrado',
                    'observaciones': f"Texto detectado: {texto_original}"
                }
                
                # Crear objeto Deteccion manualmente
                nueva_deteccion = Deteccion(**datos_deteccion)
                session.add(nueva_deteccion)
                print(f"Deteccion registrada")
                
                resultados_vinculados.append(resultado)
            
            session.commit()
            
        except Exception as e:
            session.rollback()
            print(f"Error en vinculacion: {e}")
        
        finally:
            session.close()
        
        return resultados_vinculados
    
    def obtener_estadisticas(self):
        """Obtiene estadísticas del sistema"""
        session = obtener_session()
        
        try:
            # Contar total de detecciones
            total_detecciones = session.query(Deteccion).count()
            
            # Contar detecciones exitosas (con vehículo vinculado)
            detecciones_exitosas = session.query(Deteccion).filter(
                Deteccion.vehiculo_id.isnot(None)
            ).count()
            
            # Calcular tasa de éxito
            tasa_exito = 0
            if total_detecciones > 0:
                tasa_exito = (detecciones_exitosas / total_detecciones) * 100
            
            return {
                'total_detecciones': total_detecciones,
                'detecciones_exitosas': detecciones_exitosas,
                'detecciones_no_registradas': total_detecciones - detecciones_exitosas,
                'tasa_exito': tasa_exito
            }
        
        except Exception as e:
            print(f"Error obteniendo estadísticas: {e}")
            return {
                'total_detecciones': 0,
                'detecciones_exitosas': 0,
                'detecciones_no_registradas': 0,
                'tasa_exito': 0
            }
        
        finally:
            session.close()

def probar_sistema_corregido():
    sistema = SistemaVinculacionCorregido()
    
    input_dir = "images/input"
    if not os.path.exists(input_dir):
        print(f"Carpeta no existe: {input_dir}")
        return
    
    imagenes = [f for f in os.listdir(input_dir) 
               if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not imagenes:
        print("No hay imagenes en la carpeta")
        return
    
    print("SISTEMA DE VINCULACION DE MATRICULAS (CORREGIDO)")
    print("=" * 60)
    
    for imagen in imagenes:
        ruta_imagen = os.path.join(input_dir, imagen)
        
        print(f"PROCESANDO: {imagen}")
        print("-" * 40)
        
        resultados = sistema.procesar_imagen_y_vincular(ruta_imagen, ubicacion="Entrada Principal")
        
        if resultados:
            for resultado in resultados:
                if resultado['vehiculo_encontrado']:
                    print(f"VINCULACION EXITOSA:")
                    print(f"   Matricula: {resultado['matricula']}")
                    print(f"   Vehiculo: {resultado['info_vehiculo']['marca']} {resultado['info_vehiculo']['modelo']}")
                    print(f"   Propietario: {resultado['info_propietario']['nombre']}")
                else:
                    print(f"VEHICULO NO REGISTRADO:")
                    print(f"   Matricula: {resultado['matricula']}")
        else:
            print("No se pudieron vincular matrículas")
    
    # Mostrar estadísticas
    print(f"ESTADISTICAS DEL SISTEMA")
    print("-" * 40)
    
    try:
        stats = sistema.obtener_estadisticas()
        if stats:
            for clave, valor in stats.items():
                if clave == 'tasa_exito':
                    print(f"{clave}: {valor:.2f}%")
                else:
                    print(f"{clave}: {valor}")
        else:
            print("No se pudieron obtener estadísticas")
    except Exception as e:
        print(f"Error mostrando estadísticas: {e}")

if __name__ == "__main__":
    probar_sistema_corregido()