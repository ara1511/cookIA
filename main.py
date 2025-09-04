
import sys
import os
import warnings

# Configurar TensorFlow antes de importar
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings('ignore')

# Agregar el directorio actual al path para imports
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

try:
    import tensorflow as tf
    # Solución para diferentes versiones de TensorFlow
    try:
        tf.get_logger().setLevel('ERROR')
    except AttributeError:
        # Para versiones más recientes de TensorFlow
        import logging
        tf_logger = logging.getLogger('tensorflow')
        tf_logger.setLevel(logging.ERROR)
except ImportError:
    print("❌ Error: TensorFlow no está instalado. Instálalo con: pip install tensorflow")
    sys.exit(1)

# Verificar si los módulos existen antes de importar
required_modules = [
    'controller/controller.py',
    'service/service.py', 
    'model/model.py',
    'dataset/dataset.py'
]

missing_modules = []
for module in required_modules:
    if not os.path.exists(os.path.join(current_dir, module)):
        missing_modules.append(module)

if missing_modules:
    print("❌ Error: Faltan los siguientes archivos:")
    for module in missing_modules:
        print(f"   📄 {module}")
    print("\n📁 Estructura requerida:")
    print("   cookIA/")
    print("   ├── main.py")
    print("   ├── controller/")
    print("   │   ├── __init__.py")
    print("   │   └── controller.py") 
    print("   ├── service/")
    print("   │   ├── __init__.py")
    print("   │   └── service.py")
    print("   ├── model/")
    print("   │   ├── __init__.py")
    print("   │   └── model.py")
    print("   └── dataset/")
    print("       ├── __init__.py")
    print("       └── dataset.py")
    sys.exit(1)

# Ahora importar los módulos
try:
    # Crear __init__.py si no existen
    init_files = [
        'controller/__init__.py',
        'service/__init__.py',
        'model/__init__.py', 
        'dataset/__init__.py'
    ]
    
    for init_file in init_files:
        init_path = os.path.join(current_dir, init_file)
        if not os.path.exists(init_path):
            with open(init_path, 'w') as f:
                f.write('# Package initialization\n')
            print(f"✅ Created {init_file}")
    
    from controller.controller import RecipeController
    print("✅ Módulos importados correctamente!")
    
except ImportError as e:
    print(f"❌ Error de importación: {e}")
    print("💡 Verifica que los archivos tengan la sintaxis correcta")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error inesperado: {e}")
    sys.exit(1)


def main():
    """Función principal mejorada"""
    print("🍳 GENERADOR INTELIGENTE DE RECETAS CON IA")
    print("🚀 Sistema avanzado con TensorFlow")
    print("📌 Versión 2.0 - Precisión mejorada")
    
    controller = RecipeController()
    
    while True:
        print("\n" + "="*60)
        print("📋 MENÚ PRINCIPAL")
        print("="*60)
        print("1. 🎮 Demostración avanzada")
        print("2. 🤖 Modo interactivo inteligente") 
        print("3. 🔧 Inicializar sistema")
        print("4. 📊 Ver estadísticas y categorías")
        print("5. 🏆 Ejecutar benchmark")
        print("6. 🚪 Salir")
        
        try:
            option = input("\n🔤 Selecciona una opción (1-6): ").strip()
            
            if option == "1":
                controller.run_demo()
            
            elif option == "2":
                controller.run_interactive_mode()
            
            elif option == "3":
                epochs = input("🔢 Épocas de entrenamiento (default 150): ").strip()
                try:
                    epochs = int(epochs) if epochs else 150
                    epochs = max(50, min(epochs, 500))  # Entre 50 y 500
                except:
                    epochs = 150
                controller.initialize_system(epochs=epochs)
            
            elif option == "4":
                if hasattr(controller, 'initialized') and controller.initialized:
                    controller.show_available_ingredients()
                    # Usar show_system_stats si show_detailed_stats no existe
                    if hasattr(controller, 'show_detailed_stats'):
                        controller.show_detailed_stats()
                    else:
                        controller.show_system_stats()
                else:
                    print("⚠️ Sistema no inicializado aún")
            
            elif option == "5":
                # Usar show_system_stats si run_benchmark no existe
                if hasattr(controller, 'run_benchmark'):
                    controller.run_benchmark()
                else:
                    print("⏭️  Función de benchmark no disponible")
                    controller.show_system_stats()
            
            elif option == "6":
                print("\n👋 ¡Gracias por usar el generador inteligente de recetas!")
                print("   🍽️ ¡Que disfrutes cocinando!")
                break
            
            else:
                print("❌ Opción no válida. Selecciona 1-6.")
        
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()