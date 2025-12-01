from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os
from src.config import DATABASE_URL, DATABASE_PATH

# Crear base de datos SQLAlchemy
Base = declarative_base()

class Propietario(Base):
    __tablename__ = 'propietarios'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    documento_identidad = Column(String(20), unique=True, nullable=False)
    telefono = Column(String(15))
    email = Column(String(100))
    direccion = Column(Text)
    fecha_registro = Column(DateTime, default=datetime.now)
    
    # Relación con vehículos
    vehiculos = relationship("Vehiculo", back_populates="propietario")
    
    def __repr__(self):
        return f"<Propietario(id={self.id}, nombre='{self.nombre}', documento='{self.documento_identidad}')>"

class Vehiculo(Base):
    __tablename__ = 'vehiculos'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    propietario_id = Column(Integer, ForeignKey('propietarios.id'), nullable=False)
    matricula = Column(String(20), unique=True, nullable=False)
    marca = Column(String(50))
    modelo = Column(String(50))
    color = Column(String(30))
    año = Column(Integer)
    fecha_registro = Column(DateTime, default=datetime.now)
    
    # Relaciones
    propietario = relationship("Propietario", back_populates="vehiculos")
    detecciones = relationship("Deteccion", back_populates="vehiculo")
    
    def __repr__(self):
        return f"<Vehiculo(id={self.id}, matricula='{self.matricula}', marca='{self.marca}')>"

class Deteccion(Base):
    __tablename__ = 'detecciones'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    vehiculo_id = Column(Integer, ForeignKey('vehiculos.id'), nullable=True)  # Puede ser null si no se encuentra
    matricula_detectada = Column(String(20), nullable=False)
    confianza = Column(Float, nullable=False)
    imagen_path = Column(String(255), nullable=False)
    timestamp = Column(DateTime, default=datetime.now)
    ubicacion = Column(String(100))
    procesado = Column(String(50))  # 'exitoso', 'fallido', 'pendiente'
    observaciones = Column(Text)
    
    # Relaciones
    vehiculo = relationship("Vehiculo", back_populates="detecciones")
    
    def __repr__(self):
        return f"<Deteccion(id={self.id}, matricula='{self.matricula_detectada}', confianza={self.confianza})>"

# Configuración de la base de datos
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def inicializar_bd():
    """Inicializa la base de datos y crea las tablas"""
    try:
        # Crear directorio data si no existe
        os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
        
        # Crear todas las tablas
        Base.metadata.create_all(bind=engine)
        print(" Base de datos inicializada correctamente")
        return True
    except Exception as e:
        print(f" Error inicializando base de datos: {e}")
        return False

def obtener_session():
    """Obtiene una sesión de base de datos"""
    session = SessionLocal()
    try:
        return session
    except Exception as e:
        session.close()
        raise e

# Funciones CRUD básicas
class CRUDPropietario:
    @staticmethod
    def crear(session, datos):
        """Crear un nuevo propietario"""
        propietario = Propietario(**datos)
        session.add(propietario)
        session.commit()
        return propietario
    
    @staticmethod
    def obtener_por_documento(session, documento):
        """Obtener propietario por documento de identidad"""
        return session.query(Propietario).filter(Propietario.documento_identidad == documento).first()
    
    @staticmethod
    def obtener_todos(session):
        """Obtener todos los propietarios"""
        return session.query(Propietario).all()

class CRUDVehiculo:
    @staticmethod
    def crear(session, datos):
        """Crear un nuevo vehículo"""
        vehiculo = Vehiculo(**datos)
        session.add(vehiculo)
        session.commit()
        return vehiculo
    
    @staticmethod
    def obtener_por_matricula(session, matricula):
        """Obtener vehículo por matrícula"""
        return session.query(Vehiculo).filter(Vehiculo.matricula == matricula).first()
    
    @staticmethod
    def obtener_todos(session):
        """Obtener todos los vehículos"""
        return session.query(Vehiculo).all()

class CRUDDeteccion:
    @staticmethod
    def crear(session, datos):
        """Crear una nueva detección"""
        deteccion = Deteccion(**datos)
        session.add(deteccion)
        session.commit()
        return deteccion
    
    @staticmethod
    def obtener_por_matricula(session, matricula):
        """Obtener detecciones por matrícula"""
        return session.query(Deteccion).filter(Deteccion.matricula_detectada == matricula).all()
    
    @staticmethod
    def obtener_recientes(session, limite=10):
        """Obtener las detecciones más recientes"""
        return session.query(Deteccion).order_by(Deteccion.timestamp.desc()).limit(limite).all()

if __name__ == "__main__":
    # Ejecutar solo para probar la base de datos
    inicializar_bd()