import requests
from bs4 import BeautifulSoup

def scrape_recipes_from_web(ingredient: str):
    """
    Busca recetas en la web usando el ingrediente dado.
    Retorna una lista de dicts con receta, tiempo, dificultad, etc.
    """
    url = f"https://www.recetasgratis.net/busqueda?q={ingredient}"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    results = []
    for card in soup.select(".resultado"):  # depende de la web
        title = card.select_one(".titulo").get_text(strip=True) if card.select_one(".titulo") else "Receta sin título"
        link = card.select_one("a")["href"] if card.select_one("a") else None

        results.append({
            "receta": title,
            "categoria": "web",
            "tiempo": "N/A",
            "dificultad": "N/A",
            "similaridad": 0.0,
            "url": link
        })

    return results
