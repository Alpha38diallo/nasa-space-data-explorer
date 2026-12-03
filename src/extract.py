# src/extract.py

import requests
import json
from pathlib import Path

API_KEY = "DEMO_KEY"

URL = f"https://api.nasa.gov/neo/rest/v1/feed?api_key={API_KEY}"


def extract_data():
    print("Connexion à l'API NASA...")

    response = requests.get(URL, timeout=30)
    response.raise_for_status()

    data = response.json()

    Path("data/raw").mkdir(parents=True, exist_ok=True)

    with open("data/raw/nasa_raw.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("✅ Données sauvegardées dans data/raw/nasa_raw.json")


if __name__ == "__main__":
    extract_data()