import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.metrics.pairwise import cosine_similarity


class RecipeDataset:
    def __init__(self):
        # Dataset expandido con más recetas y categorías
        self.recipes = [
            # HUEVOS
            {"ingredients": ["huevo"], "recipe": "Huevo frito: Calentar 1 cucharada de aceite, romper huevo con cuidado, cocinar 3-4 minutos hasta que la clara esté firme. Sazonar con sal.", "category": "huevos", "difficulty": "fácil", "time": 5},
            {"ingredients": ["huevo", "leche"], "recipe": "Omelette clásico: Batir 3 huevos con 2 cucharadas de leche, sal y pimienta. Cocinar en sartén antiadherente 2-3 minutos por lado hasta dorar.", "category": "huevos", "difficulty": "fácil", "time": 8},
            {"ingredients": ["huevo", "pan"], "recipe": "Huevo en el hoyo: Cortar círculo en centro del pan, colocar en sartén, romper huevo en el hoyo, cocinar 4 minutos por lado.", "category": "huevos", "difficulty": "fácil", "time": 10},
            {"ingredients": ["huevo", "cebolla"], "recipe": "Tortilla de cebolla: Sofreír 1 cebolla cortada en juliana, batir con 4 huevos, cocinar como tortilla española volteando a los 5 minutos.", "category": "huevos", "difficulty": "medio", "time": 20},
            {"ingredients": ["huevo", "jamón"], "recipe": "Huevos revueltos con jamón: Picar jamón, sofreír 2 minutos, agregar huevos batidos, revolver suavemente hasta cuajar.", "category": "huevos", "difficulty": "fácil", "time": 8},
            {"ingredients": ["huevo", "queso"], "recipe": "Omelette de queso: Batir huevos, cocinar hasta medio cuajar, agregar queso rallado, doblar por la mitad. Servir caliente.", "category": "huevos", "difficulty": "fácil", "time": 10},
            {"ingredients": ["huevo", "tomate"], "recipe": "Huevos rancheros: Sofreír tomate picado, hacer huecos, romper huevos, tapar y cocinar hasta que cuajen las claras.", "category": "huevos", "difficulty": "medio", "time": 15},
            
            # POLLO
            {"ingredients": ["pollo"], "recipe": "Pollo a la plancha: Sazonar pechuga con sal, pimienta y ajo. Cocinar 6-7 minutos por lado en plancha caliente hasta dorar.", "category": "carnes", "difficulty": "fácil", "time": 20},
            {"ingredients": ["pollo", "arroz"], "recipe": "Arroz con pollo: Dorar pollo en trozos, agregar arroz, caldo y azafrán. Cocinar tapado 20 minutos removiendo ocasionalmente.", "category": "completos", "difficulty": "medio", "time": 35},
            {"ingredients": ["pollo", "verduras"], "recipe": "Pollo salteado: Cortar pollo en tiras, saltear con brócoli, zanahoria y pimientos 12-15 minutos. Condimentar con salsa de soja.", "category": "completos", "difficulty": "medio", "time": 25},
            {"ingredients": ["pollo", "limón"], "recipe": "Pollo al limón: Marinar pollo en jugo de limón, ajo y hierbas. Hornear 25 minutos a 200°C hasta dorar.", "category": "carnes", "difficulty": "medio", "time": 40},
            {"ingredients": ["pollo", "cebolla"], "recipe": "Pollo encebollado: Dorar pollo, agregar cebolla en aros, cocinar tapado 15 minutos hasta que esté tierno.", "category": "carnes", "difficulty": "fácil", "time": 25},
            
            # PASTA
            {"ingredients": ["pasta"], "recipe": "Pasta básica: Hervir agua con sal abundante, cocinar pasta 8-10 minutos al dente según empaque. Escurrir and servir con aceite.", "category": "carbohidratos", "difficulty": "muy fácil", "time": 12},
            {"ingredients": ["pasta", "tomate"], "recipe": "Pasta napolitana: Cocinar pasta, sofreír tomate con ajo y albahaca, mezclar con pasta. Agregar queso parmesano al servir.", "category": "completos", "difficulty": "fácil", "time": 20},
            {"ingredients": ["pasta", "queso"], "recipe": "Pasta cacio e pepe: Cocinar pasta, reservar agua de cocción. Mezclar con queso pecorino and pimienta negra usando el agua.", "category": "completos", "difficulty": "medio", "time": 15},
            {"ingredients": ["pasta", "jamón"], "recipe": "Pasta carbonara: Cocinar pasta, mezclar yemas con queso, agregar jamón dorado and pasta caliente removiendo rápidamente.", "category": "completos", "difficulty": "medio", "time": 18},
            {"ingredients": ["pasta", "verduras"], "recipe": "Pasta primavera: Saltear verduras mixtas, agregar pasta cocida, aceite de oliva and hierbas frescas. Mezclar bien.", "category": "completos", "difficulty": "fácil", "time": 22},
            
            # ARROZ
            {"ingredients": ["arroz"], "recipe": "Arroz blanco perfecto: Lavar arroz, usar proporción 1:2 con agua and sal. Hervir, reducir fuego, tapar 18 minutos. Reposar 5 minutos.", "category": "carbohidratos", "difficulty": "fácil", "time": 25},
            {"ingredients": ["arroz", "verduras"], "recipe": "Arroz con verduras: Sofreír verduras, agregar arroz and caldo caliente. Cocinar 20 minutos removiendo ocasionalmente.", "category": "completos", "difficulty": "medio", "time": 30},
            {"ingredients": ["arroz", "carne"], "recipe": "Arroz con carne: Dorar carne en cubos, agregar arroz, caldo and condimentos. Cocinar tapado 25 minutos a fuego bajo.", "category": "completos", "difficulty": "medio", "time": 35},
            
            # CARNES
            {"ingredients": ["carne"], "recipe": "Bistec a la plancha: Sazonar carne con sal 30 min antes. Cocinar en plancha muy caliente 3-4 minutos por lado para término medio.", "category": "carnes", "difficulty": "fácil", "time": 15},
            {"ingredients": ["carne", "papas"], "recipe": "Carne guisada con papas: Dorar carne, agregar papas en cubos, cebolla and caldo. Guisar 40 minutos hasta que esté tierno.", "category": "completos", "difficulty": "medio", "time": 50},
            {"ingredients": ["carne", "cebolla"], "recipe": "Carne encebollada: Cocinar carne en tiras, agregar cebolla juliana, condimentar and cocinar hasta caramelizar.", "category": "carnes", "difficulty": "fácil", "time": 20},
            
            # PESCADO
            {"ingredients": ["pescado"], "recipe": "Pescado al horno: Sazonar filete con limón, sal and hierbas. Hornear 18-20 minutos a 200°C con un chorrito de aceite.", "category": "pescados", "difficulty": "fácil", "time": 25},
            {"ingredients": ["pescado", "limón"], "recipe": "Pescado al limón: Marinar pescado en limón, cocinar a la plancha 4-5 minutos por lado. Servir con limón fresco.", "category": "pescados", "difficulty": "fácil", "time": 20},
            {"ingredients": ["pescado", "arroz"], "recipe": "Paella de mariscos: Sofreír pescado, agregar arroz, caldo de pescado and azafrán. Cocinar sin remover 18 minutos.", "category": "completos", "difficulty": "difícil", "time": 45},
            
            # VERDURAS
            {"ingredients": ["verduras"], "recipe": "Verduras salteadas: Cortar verduras uniformemente, saltear en wok con aceite muy caliente 6-8 minutos. Condimentar al final.", "category": "verduras", "difficulty": "fácil", "time": 12},
            {"ingredients": ["tomate"], "recipe": "Salsa de tomate: Sofreír ajo, agregar tomate triturado, albahaca and sal. Cocinar 15 minutos hasta espesar.", "category": "salsas", "difficulty": "fácil", "time": 20},
            {"ingredients": ["cebolla"], "recipe": "Cebolla caramelizada: Cortar cebolla en juliana, cocinar a fuego bajo 25-30 minutos hasta dorar and caramelizar.", "category": "guarniciones", "difficulty": "medio", "time": 35},
            
            # PAPAS
            {"ingredients": ["papas"], "recipe": "Papas fritas caseras: Cortar papas en bastones, freír en aceite a 180°C en dos etapas: 5 min and luego 3 min hasta dorar.", "category": "guarniciones", "difficulty": "medio", "time": 25},
            {"ingredients": ["papas", "queso"], "recipe": "Papas gratinadas: Laminar papas, intercalar con queso and crema. Hornear 45 min a 180°C hasta dorar superficie.", "category": "guarniciones", "difficulty": "medio", "time": 60},
            {"ingredients": ["papas", "cebolla"], "recipe": "Papas rústicas: Cortar papas en gajos, mezclar con cebolla, aceite and romero. Hornear 35 min a 200°C.", "category": "guarniciones", "difficulty": "fácil", "time": 40},
            
            # COMBINACIONES COMPLEJAS
            {"ingredients": ["huevo", "jamón", "queso"], "recipe": "Omelette completo: Batir huevos, cocinar hasta medio cuajar, agregar jamón picado and queso. Doblar and servir.", "category": "completos", "difficulty": "medio", "time": 12},
            {"ingredients": ["pasta", "tomate", "queso"], "recipe": "Pasta pomodoro: Sofreír tomate con ajo, mezclar con pasta cocida, finalizar con queso parmesano and albahaca fresca.", "category": "completos", "difficulty": "fácil", "time": 25},
            {"ingredients": ["pollo", "arroz", "verduras"], "recipe": "Paella mixta: Dorar pollo, agregar verduras, arroz, caldo and azafrán. Cocinar 25 minutos sin remover.", "category": "completos", "difficulty": "difícil", "time": 50},
            {"ingredients": ["carne", "papas", "cebolla"], "recipe": "Guiso criollo: Dorar carne and cebolla, agregar papas, caldo and condimentos. Cocinar 45 min hasta que esté tierno.", "category": "completos", "difficulty": "medio", "time": 55}
        ]
        
        self.mlb = MultiLabelBinarizer()
        self.ingredient_vectors = None
        self.recipe_vectors = None
        self.all_ingredients = set()
        
        # Extraer todos los ingredientes únicos
        for recipe in self.recipes:
            self.all_ingredients.update(recipe["ingredients"])
        
        self.all_ingredients = sorted(list(self.all_ingredients))
        
    def prepare_data(self):
        """Prepara datos usando vectorización mejorada"""
        # Crear vectores de ingredientes
        ingredients_lists = [recipe["ingredients"] for recipe in self.recipes]
        self.ingredient_vectors = self.mlb.fit_transform(ingredients_lists)
        
        # Crear vectores de características adicionales
        difficulty_map = {"muy fácil": 0, "fácil": 1, "medio": 2, "difícil": 3}
        category_map = {cat: i for i, cat in enumerate(set(r["category"] for r in self.recipes))}
        
        additional_features = []
        recipes_text = []
        
        for recipe in self.recipes:
            # Características numéricas adicionales
            features = [
                difficulty_map[recipe["difficulty"]], 
                recipe["time"] / 60.0,  # Normalizar tiempo
                len(recipe["ingredients"]),  # Número de ingredientes
                category_map[recipe["category"]]
            ]
            additional_features.append(features)
            recipes_text.append(recipe["recipe"])
        
        # Combinar vectores de ingredientes con características adicionales
        additional_features = np.array(additional_features)
        X = np.hstack([self.ingredient_vectors, additional_features])
        
        # Crear índices de recetas como salida
        y = np.arange(len(self.recipes))
        
        return X.astype(np.float32), y, recipes_text
    
    def encode_ingredients(self, ingredients_list):
        """Codifica ingredientes de entrada (para la red neuronal - 19 características)"""
        # Convertir a formato que entiende MultiLabelBinarizer
        ingredient_vector = self.mlb.transform([ingredients_list])

        # Agregar características por defecto para ingredientes de entrada
        additional_features = np.array([[1, 0.5, len(ingredients_list), 0]])  # Valores promedio

        return np.hstack([ingredient_vector, additional_features]).astype(np.float32)

    def encode_ingredients_similarity(self, ingredients_list):
        """Codifica solo ingredientes para similaridad (15 características)"""
        return self.mlb.transform([ingredients_list]).astype(np.float32)

    def find_best_matches(self, ingredients_list, top_k=3):
        """Encuentra las mejores coincidencias usando similaridad de coseno"""
        # Usar solo la parte de ingredientes (sin características adicionales)
        input_vector = self.encode_ingredients_similarity(ingredients_list)
        
        # Calcular similaridad con todas las recetas
        similarities = cosine_similarity(input_vector, self.ingredient_vectors)[0]
        
        # Encontrar mejores coincidencias
        best_indices = np.argsort(similarities)[::-1][:top_k]
    
        matches = []
        for idx in best_indices:
            if similarities[idx] > 0:  # Solo coincidencias con algún ingrediente común
                matches.append({
                    "recipe_index": idx,
                    "similarity": similarities[idx],
                    "recipe": self.recipes[idx]
                })
        
        return matches
    
    def get_recipe_by_index(self, index):
        """Obtiene receta por índice"""
        return self.recipes[index]
