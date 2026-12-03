from sqlalchemy import create_engine

DATABASE_URL = "postgresql+psycopg2://alphadiallo@localhost:5432/nasa_db"

engine = create_engine(DATABASE_URL)

create_table_query = """
CREATE TABLE IF NOT EXISTS asteroids (
    id BIGINT PRIMARY KEY,
    name VARCHAR(255),
    absolute_magnitude FLOAT,
    hazardous BOOLEAN,
    diameter_min_m FLOAT,
    diameter_max_m FLOAT,
    approach_date DATE,
    velocity_kph FLOAT,
    miss_distance_km FLOAT
);
"""

with engine.connect() as conn:
    conn.exec_driver_sql(create_table_query)
    conn.commit()

print("✅ Table asteroids créée")