from service.service import RecipeGeneratorService


class RecipeController:
    def __init__(self):
        self.service = RecipeGeneratorService()
        self.initialized = False
    
    def initialize_system(self, epochs=100):
        """Inicializa y entrena todo el sistema"""
        try:
            print("🍳 === GENERADOR DE RECETAS CON IA ===")
            print("🚀 Inicializando sistema...")
            
            self.service.train_model(epochs=epochs)
            self.initialized = True
            
            print("\n✅ Sistema inicializado correctamente!")
            print("🎉 Listo para generar recetas!")
            
            return True
            
        except Exception as e:
            print(f"❌ Error inicializando sistema: {e}")
            return False
    
    def generate_recipe_from_input(self, user_input):
        """Genera receta desde entrada de usuario"""
        if not self.initialized:
            return {"error": "Sistema no inicializado. Ejecuta initialize_system() primero."}
        
        try:
            result = self.service.generate_recipe(user_input)
            return result
        
        except Exception as e:
            return {"error": f"Error generando receta: {str(e)}"}
    
    def show_available_ingredients(self):
        """Muestra ingredientes disponibles"""
        ingredients = self.service.get_available_ingredients()
        print(f"📋 Ingredientes disponibles ({len(ingredients)}):")
        print("   " + ", ".join(ingredients))
        return ingredients
    
    def show_system_stats(self):
        """Muestra estadísticas del sistema"""
        stats = self.service.get_system_stats()
        print("\n📊 Estadísticas del sistema:")
        print(f"   Estado: {'✅ Entrenado' if stats['trained'] else '❌ No entrenado'}")
        print(f"   Total recetas: {stats['total_recipes']}")
        print(f"   Ingredientes disponibles: {stats['available_ingredients']}")
        
        if stats['trained'] and 'final_accuracy' in stats:
            print(f"   Precisión del modelo: {stats['final_accuracy']:.2%}")
            print(f"   Épocas de entrenamiento: {stats['training_epochs']}")
    
    def run_interactive_mode(self):
        """Modo interactivo para usuario"""
        if not self.initialized:
            print("⚠️  Sistema no inicializado. Inicializando...")
            if not self.initialize_system():
                return
        
        print("\n" + "="*60)
        print("🤖 MODO INTERACTIVO - GENERADOR DE RECETAS")
        print("="*60)
        
        self.show_available_ingredients()
        self.show_system_stats()
        
        print(f"\n💡 ¿Cómo usar?")
        print("   • Ingresa uno o más ingredientes separados por comas")
        print("   • Ejemplos: 'huevo', 'pollo,arroz', 'pasta,tomate,queso'")
        print("   • Escribe 'help' para ayuda")
        print("   • Escribe 'stats' para ver estadísticas")
        print("   • Escribe 'ingredients' para ver ingredientes disponibles")
        print("   • Escribe 'salir' para terminar")
        print("\n" + "-"*60)
        
        while True:
            try:
                user_input = input("\n🍳 Ingredientes: ").strip()
                
                if user_input.lower() in ['salir', 'exit', 'quit', 'q']:
                    print("\n👋 ¡Gracias por usar el generador de recetas!")
                    print("   ¡Que disfrutes cocinando! 🍽️")
                    break
                
                elif user_input.lower() in ['help', 'ayuda', 'h']:
                    print("\n📚 AYUDA:")
                    print("   • Ingresa ingredientes separados por comas")
                    print("   • El sistema buscará la mejor receta")
                    print("   • Prueba combinaciones diferentes")
                    print("   • Usa ingredientes de la lista disponible para mejores resultados")
                    continue
                
                elif user_input.lower() in ['stats', 'estadisticas']:
                    self.show_system_stats()
                    continue
                
                elif user_input.lower() in ['ingredients', 'ingredientes']:
                    self.show_available_ingredients()
                    continue
                
                elif not user_input:
                    print("⚠️  Por favor ingresa al menos un ingrediente.")
                    continue
                
                # Generar receta
                print("🔄 Generando receta...")
                result = self.generate_recipe_from_input(user_input)
                
                if result.get("success", False):
                    print(f"\n🍳 ¡RECETA ENCONTRADA!")
                    print(f"📋 Ingredientes: {', '.join(result['ingredients'])}")
                    print(f"👨‍🍳 Receta: {result['recipe']}")
                    print(f"🎯 Confianza: {result['confidence']:.1%}")
                    
                    if result['confidence'] < 0.5:
                        print("💡 Tip: La confianza es baja, intenta con ingredientes más comunes")
                
                else:
                    print(f"❌ {result.get('error', 'Error desconocido')}")
                    print("💡 Intenta con otros ingredientes o verifica la ortografía")
            
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")
    
    def run_demo(self):
        """Ejecuta demostración automática"""
        print("\n🎮 === DEMOSTRACIÓN AUTOMÁTICA ===")
        
        if not self.initialized:
            self.initialize_system(epochs=50)  # Entrenamiento más rápido para demo
        
        test_cases = [
            "huevo",
            "huevo,leche", 
            "pollo,arroz",
            "pasta,tomate",
            "carne,papas",
            "pescado",
            "verduras"
        ]
        
        print(f"\n🧪 Probando {len(test_cases)} casos de prueba...")
        print("-"*60)
        
        for i, ingredients in enumerate(test_cases, 1):
            print(f"\n{i}. Ingredientes: {ingredients}")
            result = self.generate_recipe_from_input(ingredients)
            
            if result.get("success", False):
                print(f"   📝 Receta: {result['recipe']}")
                print(f"   🎯 Confianza: {result['confidence']:.1%}")
            else:
                print(f"   ❌ Error: {result.get('error', 'Desconocido')}")
        
        print("\n✅ Demostración completada!")
    
    def show_detailed_stats(self):
        """Muestra estadísticas detalladas"""
        print("\n📊 Estadísticas detalladas:")
        print(f"   Total recetas: {len(self.service.dataset.recipes)}")
        print(f"   Ingredientes únicos: {len(self.service.dataset.all_ingredients)}")
        
        # Contar recetas por categoría
        categories = {}
        for recipe in self.service.dataset.recipes:
            cat = recipe["category"]
            categories[cat] = categories.get(cat, 0) + 1
        
        print("\n📈 Recetas por categoría:")
        for cat, count in categories.items():
            print(f"   • {cat}: {count}")
    
    def run_benchmark(self):
        """Ejecuta benchmark del sistema"""
        print("\n🏆 === BENCHMARK DEL SISTEMA ===")
        
        if not self.initialized:
            print("⚠️  Inicializando sistema para benchmark...")
            self.initialize_system(epochs=100)
        
        print("🧪 Ejecutando pruebas de rendimiento...")
        
        # Test de velocidad de predicción
        import time
        test_ingredients = ["huevo", "pollo,arroz", "pasta,tomate,queso"]
        
        times = []
        for ingredients in test_ingredients:
            start_time = time.time()
            result = self.generate_recipe_from_input(ingredients)
            end_time = time.time()
            times.append(end_time - start_time)
            
            if result.get("success", False):
                print(f"   ✅ {ingredients}: {times[-1]:.3f}s")
            else:
                print(f"   ❌ {ingredients}: Error")
        
        avg_time = sum(times) / len(times) if times else 0
        print(f"\n⏱️  Tiempo promedio de predicción: {avg_time:.3f} segundos")
        print("🎯 Benchmark completado!")