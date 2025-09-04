# 🍳 CookIA - Asistente Inteligente de Cocina

CookIA es una aplicación inteligente que te ayuda a cocinar y gestionar recetas de manera eficiente. Utiliza inteligencia artificial para sugerir recetas, evaluar dificultades y crear un historial personalizado de tus aventuras culinarias.

## 📁 Estructura del Proyecto

```
COOKIA/
├── .venv/                     # Entorno virtual de Python
├── controller/                # Controladores de la aplicación
│   ├── __pycache__/          # Cache de Python
│   ├── __init__.py           # Inicializador del módulo
│   └── controller.py         # Lógica principal del controlador
├── dataset/                   # Datos y datasets
│   ├── __pycache__/          # Cache de Python
│   ├── __init__.py           # Inicializador del módulo
│   └── dataset.py            # Manejo y procesamiento de datos
├── model/                     # Modelos de IA y lógica de negocio
│   ├── __pycache__/          # Cache de Python
│   ├── __init__.py           # Inicializador del módulo
│   └── model.py              # Modelos de machine learning
├── scripts/                   # Scripts y archivos de configuración
│   ├── __pycache__/          # Cache de Python
│   ├── __init__.py           # Inicializador del módulo
│   ├── historial.json        # Historial de recetas y cocinas
│   └── predictor.py          # Predicciones y sugerencias de IA
├── service/                   # Servicios y lógica de aplicación
│   ├── __init__.py           # Inicializador del módulo
│   └── main.py               # Punto de entrada principal
└── requirements.txt           # Dependencias de Python
```

## 🚀 Características Principales

- **Gestión de Recetas**: Almacena y organiza tus recetas favoritas
- **Historial Inteligente**: Registra automáticamente tus sesiones de cocina con fecha y hora
- **Predicción de Dificultad**: Evalúa la complejidad de las recetas usando IA
- **Categorización Automática**: Organiza recetas por categorías (huevos, salsas, etc.)
- **Similarity Score**: Encuentra recetas similares basadas en ingredientes y técnicas

## 📊 Ejemplo de Datos

El sistema maneja recetas con la siguiente estructura:

```json
{
  "fecha": "2025-09-03 20:53:00",
  "ingredientes": ["huevo", "tomate"],
  "resultados": [
    {
      "receta": "Huevos rancheros: Sofreír tomate picado...",
      "categoria": "huevos",
      "tiempo": 15,
      "dificultad": "medio",
      "similaridad": 1.0
    }
  ]
}
```

## 🛠️ Instalación

1. **Clona el repositorio**:

```bash
git clone [tu-repositorio]
cd COOKIA
```

2. **Crea y activa el entorno virtual**:

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
```

3. **Instala las dependencias**:

```bash
pip install -r requirements.txt
```

## 🎯 Uso

### Ejecutar la aplicación principal:

```bash
python service/main.py
```

### Usar el predictor de recetas:

```bash
python scripts/predictor.py
```

## 📝 Componentes

### Controller

Maneja la lógica de control de la aplicación, procesando solicitudes de usuarios y coordinando entre modelos y servicios.

### Dataset

Gestiona los datos de recetas, ingredientes y historiales. Incluye funciones para cargar, procesar y guardar información culinaria.

### Model

Contiene los modelos de inteligencia artificial para:

- Predicción de dificultad de recetas
- Cálculo de similaridad entre recetas
- Categorización automática

### Scripts

Incluye utilidades y scripts auxiliares:

- `historial.json`: Base de datos local de sesiones de cocina
- `predictor.py`: Motor de predicciones y sugerencias

### Service

Punto de entrada y servicios principales de la aplicación.

## 👨‍🍳 Autor

Desarrollado por Ara para hacer la cocina más divertida.❤️🍳

---

_¿Listo para cocinar con inteligencia artificial? ¡Que comience la aventura culinaria! 🚀🍽️_
