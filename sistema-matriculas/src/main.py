import os
import sys

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_banner():
    print("╔══════════════════════════════════════════════════════════╗")
    print("║       SISTEMA DE DETECCIÓN DE MATRÍCULAS VEHICULARES     ║")
    print("╚══════════════════════════════════════════════════════════╝")

def mostrar_menu():
    print("\nMENÚ PRINCIPAL:")
    print("1. Procesar imágenes y buscar en base de datos")
    print("2. Agregar/ver vehículos y propietarios")
    print("3. Verificar sistema")
    print("4. Salir")
    print("-" * 60)
    
    return input("Seleccione una opción: ").strip()

def ejecutar_opcion(opcion):
    if opcion == '1':
        limpiar_pantalla()
        print("PROCESANDO IMÁGENES...")
        print("-" * 60)
        
        # Verificar si hay imágenes
        input_dir = "images/input"
        if not os.path.exists(input_dir):
            print(f"Error: No existe la carpeta {input_dir}")
            print("Creando carpeta...")
            os.makedirs(input_dir)
            print(f"Por favor, coloca imágenes en: {os.path.abspath(input_dir)}")
        else:
            imagenes = [f for f in os.listdir(input_dir) 
                       if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            
            if not imagenes:
                print(f"No hay imágenes en {input_dir}")
                print(f"Coloca imágenes en: {os.path.abspath(input_dir)}")
            else:
                print(f"Imágenes encontradas: {len(imagenes)}")
                for img in imagenes:
                    print(f"  • {img}")
                
                print("\nEjecutando sistema...")
                try:
                    os.system("python sistema_completo.py")
                except:
                    print("Error ejecutando el sistema")
    
    elif opcion == '2':
        limpiar_pantalla()
        print("GESTIÓN DE BASE DE DATOS")
        print("-" * 60)
        
        try:
            os.system("python agregar_datos.py")
        except:
            print("Error abriendo gestor de base de datos")
    
    elif opcion == '3':
        limpiar_pantalla()
        print("VERIFICACIÓN DEL SISTEMA")
        print("-" * 60)
        
        try:
            os.system("python verificar_bd.py")
        except:
            print("Error verificando sistema")
    
    elif opcion == '4':
        print("\nSaliendo del sistema...")
        return False
    
    else:
        print("\nOpción no válida")
    
    input("\nPresiona Enter para continuar...")
    return True

def main():
    continuar = True
    
    while continuar:
        limpiar_pantalla()
        mostrar_banner()
        opcion = mostrar_menu()
        continuar = ejecutar_opcion(opcion)

if __name__ == "__main__":
    main()