# scripts/predictor.py
import sys
import os
import json
from datetime import datetime

# Agregar la carpeta raíz al sys.path (para que encuentre dataset/)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dataset.dataset import RecipeDataset


def guardar_historial(ingredientes, matches):
    """Guarda las búsquedas y resultados en historial.json"""
    ruta_historial = os.path.join(os.path.dirname(__file__), "historial.json")

    # Cargar historial existente si ya hay un archivo
    if os.path.exists(ruta_historial):
        with open(ruta_historial, "r", encoding="utf-8") as f:
            try:
                historial = json.load(f)
            except json.JSONDecodeError:
                historial = []
    else:
        historial = []

    # Crear nuevo registro
    registro = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ingredientes": ingredientes,
        "resultados": []
    }

    if not matches:
        registro["resultados"].append({"mensaje": "❌ No se encontraron recetas"})
    else:
        for match in matches:
            recipe = match["recipe"]
            registro["resultados"].append({
                "receta": recipe["recipe"],
                "categoria": recipe["category"],
                "tiempo": recipe["time"],
                "dificultad": recipe["difficulty"],
                "similaridad": round(float(match["similarity"]), 2)
            })

    # Agregar registro al historial
    historial.append(registro)

    # Guardar en JSON
    with open(ruta_historial, "w", encoding="utf-8") as f:
        json.dump(historial, f, indent=4, ensure_ascii=False)


def main():
    # Inicializar dataset
    dataset = RecipeDataset()
    dataset.prepare_data()

    print("👩‍🍳 Bienvenido a cookIA")
    print("Escribí los ingredientes separados por coma (ej: huevo, queso, tomate)")
    print("O escribí 'salir' para terminar.\n")

    while True:
        user_input = input("👉 Ingredientes: ").strip().lower()

        if user_input == "salir":
            print("👋 ¡Gracias por usar cookIA!")
            break

        # Convertir a lista de ingredientes
        ingredients = [ing.strip() for ing in user_input.split(",") if ing.strip()]

        if not ingredients:
            print("⚠️ No ingresaste ingredientes. Probá de nuevo.\n")
            continue

        print(f"\n🔎 Ingredientes ingresados: {ingredients}")
        print("Recetas sugeridas:\n")

        matches = dataset.find_best_matches(ingredients, top_k=3)

        if not matches:
            print("⚠️ No se encontraron recetas con esos ingredientes.\n")
        else:
            for i, match in enumerate(matches, 1):
                recipe = match["recipe"]
                print(f"{i}. {recipe['recipe']}")
                print(f"   🏷️ Categoría: {recipe['category']}")
                print(f"   ⏱️ Tiempo: {recipe['time']} minutos")
                print(f"   🎯 Dificultad: {recipe['difficulty']}")
                print(f"   📊 Similaridad: {match['similarity']:.2f}")
                print("-" * 60)

        # Guardar búsqueda en historial JSON
        guardar_historial(ingredients, matches)


if __name__ == "__main__":
    main()
