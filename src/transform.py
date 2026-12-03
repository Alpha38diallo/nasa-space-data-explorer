import json
import pandas as pd
from pathlib import Path


def transform_data():
    print("Transformation des données NASA...")

    with open("data/raw/nasa_raw.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    asteroids = []

    for date, neo_list in data["near_earth_objects"].items():

        for asteroid in neo_list:

            approach = asteroid["close_approach_data"][0]

            asteroids.append({
                "id": asteroid["id"],
                "name": asteroid["name"],
                "absolute_magnitude": asteroid["absolute_magnitude_h"],
                "hazardous": asteroid["is_potentially_hazardous_asteroid"],
                "diameter_min_m":
                    asteroid["estimated_diameter"]["meters"]["estimated_diameter_min"],
                "diameter_max_m":
                    asteroid["estimated_diameter"]["meters"]["estimated_diameter_max"],
                "approach_date":
                    approach["close_approach_date"],
                "velocity_kph":
                    float(approach["relative_velocity"]["kilometers_per_hour"]),
                "miss_distance_km":
                    float(approach["miss_distance"]["kilometers"])
            })

    df = pd.DataFrame(asteroids)

    Path("data/processed").mkdir(parents=True, exist_ok=True)

    output_file = "data/processed/asteroids.csv"

    df.to_csv(output_file, index=False)

    print(f"✅ {len(df)} astéroïdes enregistrés dans {output_file}")


if __name__ == "__main__":
    transform_data() 