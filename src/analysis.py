import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# CONFIGURATION
# =========================

sns.set_style("whitegrid")

# =========================
# LOAD DATA
# =========================

df = pd.read_csv("data/processed/asteroids.csv")

# Calcul du diamètre moyen
df["avg_diameter_m"] = (
    df["diameter_min_m"]
    + df["diameter_max_m"]
) / 2

# Résumé du dataset
print("\n========== DATASET SUMMARY ==========")
print(f"Asteroids analysed: {len(df)}")
print(f"Potentially hazardous: {df['hazardous'].sum()}")
print(f"Safe asteroids: {(~df['hazardous']).sum()}")
print("=====================================\n")

# =========================
# TOP 10 LARGEST ASTEROIDS
# =========================

top_largest = (
    df.nlargest(10, "avg_diameter_m")
      .sort_values("avg_diameter_m", ascending=True)
)

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=top_largest,
    x="avg_diameter_m",
    y="name",
    hue="name",
    palette="viridis",
    legend=False
)

for i, value in enumerate(top_largest["avg_diameter_m"]):
    ax.text(
        value + 5,
        i,
        f"{value:.0f} m",
        va="center"
    )

plt.title("Top 10 Largest Asteroids")
plt.xlabel("Average Diameter (m)")
plt.ylabel("Asteroid")

plt.tight_layout()
plt.savefig("dashboard/assets/top10_largest.png")
plt.close()

# =========================
# TOP 10 CLOSEST ASTEROIDS
# =========================

top_closest = (
    df.nsmallest(10, "miss_distance_km")
      .sort_values("miss_distance_km", ascending=False)
)

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=top_closest,
    x="miss_distance_km",
    y="name",
    hue="name",
    palette="Blues_r",
    legend=False
)

for i, value in enumerate(top_closest["miss_distance_km"]):
    ax.text(
        value,
        i,
        f"{value/1_000_000:.2f}M km",
        va="center"
    )

plt.title("Top 10 Closest Asteroids")
plt.xlabel("Miss Distance (km)")
plt.ylabel("Asteroid")

plt.tight_layout()
plt.savefig("dashboard/assets/top10_closest.png")
plt.close()

# =========================
# TOP 10 FASTEST ASTEROIDS
# =========================

top_fastest = (
    df.nlargest(10, "velocity_kph")
      .sort_values("velocity_kph", ascending=True)
)

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=top_fastest,
    x="velocity_kph",
    y="name",
    hue="name",
    palette="magma",
    legend=False
)

for i, value in enumerate(top_fastest["velocity_kph"]):
    ax.text(
        value + 1000,
        i,
        f"{value:,.0f} km/h",
        va="center"
    )

plt.title("Top 10 Fastest Asteroids")
plt.xlabel("Velocity (km/h)")
plt.ylabel("Asteroid")

plt.tight_layout()
plt.savefig("dashboard/assets/top10_velocity.png")
plt.close()

# =========================
# HAZARDOUS VS SAFE
# =========================

hazard_counts = (
    df["hazardous"]
    .map({
        False: "Safe",
        True: "Hazardous"
    })
    .value_counts()
)

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=hazard_counts.index,
    y=hazard_counts.values,
    hue=hazard_counts.index,
    palette=["green", "red"],
    legend=False
)

for i, value in enumerate(hazard_counts.values):
    ax.text(
        i,
        value + 0.3,
        str(value),
        ha="center",
        fontsize=11,
        fontweight="bold"
    )

plt.title("Dangerous vs Non-Dangerous Asteroids")
plt.xlabel("Category")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("dashboard/assets/hazardous_vs_safe.png")
plt.close()

print("✅ All charts generated in dashboard/assets/")
