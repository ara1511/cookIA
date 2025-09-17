from dataset.dataset import RecipeDataset
from service.scraper import scrape_recipes_from_web
import json
import datetime

HISTORIAL_FILE = "scripts/historial.json"


class RecipeGeneratorService:
    def __init__(self):
        self.dataset = RecipeDataset()
        self.dataset.prepare_data()
        self.trained = False
        self.training_epochs = 0
        self.final_accuracy = None

    def train_model(self, epochs=100):
        """Simula el entrenamiento del modelo"""
        # 🚀 Podés conectar acá un modelo real con TensorFlow si querés
        print(f"🔄 Entrenando modelo con {epochs} épocas...")
        self.trained = True
        self.training_epochs = epochs
        self.final_accuracy = 0.92  # valor simulado
        print("✅ Modelo entrenado!")

    def generate_recipe(self, user_input: str):
        """Genera recetas a partir de los ingredientes"""
        ingredients = [ing.strip().lower() for ing in user_input.split(",")]

        matches = self.dataset.find_best_matches(ingredients)

        if matches:  # Encontró recetas en dataset
            resultados = [
                {
                    "receta": m["recipe"]["recipe"],
                    "categoria": m["recipe"]["category"],
                    "tiempo": m["recipe"]["time"],
                    "dificultad": m["recipe"]["difficulty"],
                    "similaridad": round(m["similarity"], 2)
                }
                for m in matches
            ]
        else:  # fallback a web scraping
            print("⚠️ No se encontraron recetas en dataset, usando web scraping...")
            scraped = scrape_recipes_from_web(ingredients[0])
            resultados = scraped if scraped else [{
                "receta": "No se encontraron recetas",
                "categoria": "-",
                "tiempo": "-",
                "dificultad": "-",
                "similaridad": 0.0
            }]

        # Guardar historial
        try:
            with open(HISTORIAL_FILE, "r", encoding="utf-8") as f:
                historial = json.load(f)
        except FileNotFoundError:
            historial = []

        historial.append({
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "ingredientes": ingredients,
            "resultados": resultados
        })

        with open(HISTORIAL_FILE, "w", encoding="utf-8") as f:
            json.dump(historial, f, indent=4, ensure_ascii=False)

        return {
            "success": True,
            "ingredients": ingredients,
            "recipe": resultados[0]["receta"],
            "confidence": resultados[0]["similaridad"],
            "all_matches": resultados
        }

    def get_available_ingredients(self):
        """Devuelve todos los ingredientes conocidos en el dataset"""
        return list(self.dataset.all_ingredients)

    def get_system_stats(self):
        """Devuelve estadísticas del sistema"""
        return {
            "trained": self.trained,
            "training_epochs": self.training_epochs,
            "final_accuracy": self.final_accuracy,
            "total_recipes": len(self.dataset.recipes),
            "available_ingredients": len(self.dataset.all_ingredients)
        }
