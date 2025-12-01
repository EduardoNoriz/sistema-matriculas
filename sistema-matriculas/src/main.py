def main():
    print("Sistema de Detección de Matrículas")
    print("=====================================")
    
    # Aquí irá la lógica principal
    from src.detector import DetectorMatriculas
    from src.database import inicializar_bd
    
    # Inicializar componentes
    inicializar_bd()
    detector = DetectorMatriculas()
    
    print("✅ Sistema iniciado correctamente")

if __name__ == "__main__":
    main()