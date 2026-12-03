# src/analysis.py

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Charger les données
df = pd.read_csv("data/processed/asteroids.csv")

# Créer le dossier des graphiques
Path("dashboard/assets").mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 1. Astéroïdes dangereux vs non dangereux
# --------------------------------------------------

hazardous_counts = df["hazardous"].value_counts()

plt.figure(figsize=(6, 4))
hazardous_counts.plot(kind="bar")
plt.title("Dangerous vs Non-Dangerous Asteroids")
plt.xlabel("Hazardous")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("dashboard/assets/hazardous_vs_safe.png")
plt.close()

# --------------------------------------------------
# 2. Top 10 plus gros astéroïdes
# --------------------------------------------------

df["avg_diameter"] = (
    df["diameter_min_m"] + df["diameter_max_m"]
) / 2

largest = df.nlargest(10, "avg_diameter")

plt.figure(figsize=(10, 6))
plt.barh(largest["name"], largest["avg_diameter"])
plt.title("Top 10 Largest Asteroids")
plt.xlabel("Average Diameter (m)")
plt.tight_layout()
plt.savefig("dashboard/assets/top10_largest.png")
plt.close()

# --------------------------------------------------
# 3. Top 10 plus proches de la Terre
# --------------------------------------------------

closest = df.nsmallest(10, "miss_distance_km")

plt.figure(figsize=(10, 6))
plt.barh(closest["name"], closest["miss_distance_km"])
plt.title("Top 10 Closest Asteroids")
plt.xlabel("Miss Distance (km)")
plt.tight_layout()
plt.savefig("dashboard/assets/top10_closest.png")
plt.close()

# --------------------------------------------------
# 4. Distribution des vitesses
# --------------------------------------------------

plt.figure(figsize=(8, 5))
plt.hist(df["velocity_kph"], bins=15)
plt.title("Asteroid Velocity Distribution")
plt.xlabel("Velocity (km/h)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("dashboard/assets/velocity_distribution.png")
plt.close()

print("✅ Graphiques générés dans dashboard/assets/")
