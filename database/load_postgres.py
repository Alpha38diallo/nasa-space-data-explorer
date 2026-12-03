import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "postgresql+psycopg2://alphadiallo@localhost:5432/nasa_db"

engine = create_engine(DATABASE_URL)

print("Lecture du CSV...")

df = pd.read_csv("data/processed/asteroids.csv")

df.to_sql(
    "asteroids",
    engine,
    if_exists="append",
    index=False
)

print(f"✅ {len(df)} astéroïdes chargés dans PostgreSQL")
