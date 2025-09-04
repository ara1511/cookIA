# service/service.py
import sys
import os
import numpy as np

# Agregar el directorio raíz al path para importar módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dataset.dataset import RecipeDataset
from model.model import RecipeNeuralNetwork


class RecipeGeneratorService:
    def __init__(self):
        self.dataset = RecipeDataset()
        self.model = None
        self.is_trained = False
        self.training_history = None
    
    def train_model(self, epochs=200):
        """Entrena el modelo mejorado"""
        print("🔄 Preparando dataset expandido...")
        X, y, recipes_text = self.dataset.prepare_data()
        
        print(f"📊 Dataset cargado:")
        print(f"   • {len(self.dataset.recipes)} recetas únicas")
        print(f"   • {len(self.dataset.all_ingredients)} ingredientes diferentes")
        print(f"   • {X.shape[1]} características por receta")
        
        print("🧠 Creando red neuronal avanzada...")
        input_dim = X.shape[1]
        output_dim = len(self.dataset.recipes)
        self.model = RecipeNeuralNetwork(input_dim, output_dim)
        
        print(f"🏗️ Arquitectura: {input_dim} → 256 → 128 → 64 → {output_dim}")
        
        print("🎯 Iniciando entrenamiento intensivo...")
        self.training_history = self.model.train(X, y, epochs=epochs)
        self.is_trained = True
        
        # Estadísticas finales
        final_acc = self.training_history.history['accuracy'][-1]
        final_val_acc = self.training_history.history.get('val_accuracy', [0])[-1]
        final_top_k = self.training_history.history.get('top_k_categorical_accuracy', [0])[-1]
        
        print(f"✅ Entrenamiento completado!")
        print(f"   📈 Precisión final: {final_acc:.1%}")
        print(f"   📊 Precisión validación: {final_val_acc:.1%}")
        print(f"   🎯 Top-3 precisión: {final_top_k:.1%}")
        
        return self.training_history
    
    def generate_recipe(self, ingredients_input):
        """Generación de recetas mejorada con múltiples opciones"""
        if not self.is_trained:
            raise Exception("❌ El modelo no ha sido entrenado. Ejecuta train_model() primero.")
        
        # Procesar entrada
        if isinstance(ingredients_input, str):
            ingredients = [ing.strip().lower() for ing in ingredients_input.split(',')]
        else:
            ingredients = [ing.strip().lower() for ing in ingredients_input]
        
        ingredients = [ing for ing in ingredients if ing]
        
        if not ingredients:
            return {"error": "No se proporcionaron ingredientes válidos"}
        
        # Filtrar ingredientes válidos
        valid_ingredients = [ing for ing in ingredients if ing in self.dataset.all_ingredients]
        invalid_ingredients = [ing for ing in ingredients if ing not in self.dataset.all_ingredients]
        
        if not valid_ingredients:
            return {
                "error": f"Ningún ingrediente reconocido: {', '.join(ingredients)}",
                "available_ingredients": self.dataset.all_ingredients[:10],
                "success": False
            }
        
        try:
            # Método 1: Búsqueda por similaridad (más preciso para ingredientes exactos)
            similarity_matches = self.dataset.find_best_matches(valid_ingredients, top_k=3)
            
            # Método 2: Predicción neuronal - usar encode_ingredients completo
            X_input = self.dataset.encode_ingredients(valid_ingredients)
            neural_indices, neural_probs = self.model.predict_top_k(X_input, k=3)
            
            # Combinar resultados priorizando similaridad alta
            best_recipes = []
            
            # Agregar matches de alta similaridad primero
            for match in similarity_matches:
                if match["similarity"] > 0.3:  # Umbral de similaridad
                    recipe = match["recipe"]
                    best_recipes.append({
                        "recipe": recipe["recipe"],
                        "confidence": match["similarity"],
                        "method": "similarity",
                        "category": recipe["category"],
                        "difficulty": recipe["difficulty"],
                        "time": recipe["time"],
                        "matching_ingredients": [ing for ing in recipe["ingredients"] if ing in valid_ingredients]
                    })
            
            # Si no hay matches de alta similaridad, usar predicciones neuronales
            if not best_recipes:
                for idx, prob in zip(neural_indices, neural_probs):
                    recipe = self.dataset.get_recipe_by_index(idx)
                    best_recipes.append({
                        "recipe": recipe["recipe"],
                        "confidence": float(prob),
                        "method": "neural",
                        "category": recipe["category"],
                        "difficulty": recipe["difficulty"], 
                        "time": recipe["time"],
                        "matching_ingredients": [ing for ing in recipe["ingredients"] if ing in valid_ingredients]
                    })
            
            # Tomar la mejor receta
            best_recipe = best_recipes[0]
            
            return {
                "ingredients": valid_ingredients,
                "invalid_ingredients": invalid_ingredients,
                "recipe": best_recipe["recipe"],
                "confidence": best_recipe["confidence"],
                "method": best_recipe["method"],
                "category": best_recipe["category"],
                "difficulty": best_recipe["difficulty"],
                "cooking_time": best_recipe["time"],
                "matching_ingredients": best_recipe["matching_ingredients"],
                "alternative_recipes": best_recipes[1:3] if len(best_recipes) > 1 else [],
                "success": True
            }
            
        except Exception as e:
            return {
                "error": f"Error en predicción: {str(e)}",
                "ingredients": valid_ingredients,
                "success": False
            }
    
    def get_available_ingredients(self):
        """Lista de ingredientes disponibles"""
        return sorted(list(self.dataset.all_ingredients))
    
    def get_recipes_by_category(self, category=None):
        """Obtiene recetas por categoría"""
        if category:
            return [r for r in self.dataset.recipes if r["category"] == category]
        else:
            categories = {}
            for recipe in self.dataset.recipes:
                cat = recipe["category"]
                if cat not in categories:
                    categories[cat] = []
                categories[cat].append(recipe)
            return categories
    
    def get_system_stats(self):
        """Obtiene estadísticas del sistema"""
        stats = {
            "trained": self.is_trained,
            "total_recipes": len(self.dataset.recipes),
            "available_ingredients": len(self.dataset.all_ingredients)
        }
        
        if self.is_trained and self.training_history:
            stats["final_accuracy"] = self.training_history.history['accuracy'][-1]
            stats["training_epochs"] = len(self.training_history.history['accuracy'])
        
        return stats