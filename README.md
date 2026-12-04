# 🚀 NASA Space Data Explorer

NASA Space Data Explorer is an end-to-end Data Engineering and Data Analysis project that extracts Near-Earth Asteroid (NEA) data from the NASA API, transforms and stores it in PostgreSQL, and generates insightful visualizations about asteroid size, velocity, proximity to Earth, and potential hazard levels.

The project demonstrates a complete ETL pipeline, database integration, analytical querying, and data visualization using Python.

---

## 📌 Project Overview

This project automatically:

- Extracts asteroid data from the NASA Near Earth Object (NeoWs) API
- Cleans and transforms raw JSON data
- Stores processed data in CSV format
- Loads data into PostgreSQL
- Performs exploratory data analysis
- Generates visualizations and insights

The final dataset includes:

- Asteroid names
- Diameter estimates
- Velocity measurements
- Distance from Earth
- Hazard classifications
- Approach dates

---

## 🏗️ Project Architecture

```text
NASA API
   │
   ▼
extract.py
   │
   ▼
Raw JSON Data
(data/raw)
   │
   ▼
transform.py
   │
   ▼
Processed CSV
(data/processed)
   │
   ▼
PostgreSQL Database
(database)
   │
   ▼
analysis.py
   │
   ▼
Charts & Insights
(dashboard/assets)
```

---

## 🛠️ Technologies Used

### Programming Language

- Python 3.11

### Data Processing

- Pandas

### API Integration

- Requests

### Database

- PostgreSQL
- SQLAlchemy
- Psycopg2

### Data Visualization

- Matplotlib
- Seaborn

### Version Control

- Git
- GitHub

### Environment Management

- Python Virtual Environment (venv)

---

## 📂 Project Structure

```text
nasa-space-data-explorer/
│
├── data/
│   ├── raw/
│   │   └── nasa_raw.json
│   │
│   └── processed/
│       └── asteroids.csv
│
├── database/
│   ├── create_tables.py
│   └── load_postgres.py
│
├── dashboard/
│   └── assets/
│       ├── hazardous_vs_safe.png
│       ├── top10_closest.png
│       ├── top10_largest.png
│       └── top10_velocity.png
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── analysis.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📥 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Alpha38diallo/nasa-space-data-explorer.git
cd nasa-space-data-explorer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ PostgreSQL Setup

Create the database:

```sql
CREATE DATABASE nasa_db;
```

Connect to the database:

```sql
\c nasa_db
```

Verify existing databases:

```sql
\l
```

---

## 🚀 Running the Project

### Step 1: Extract Data from NASA

```bash
python src/extract.py
```

Expected output:

```text
✅ Data retrieved from NASA API
✅ Raw JSON saved
```

---

### Step 2: Transform the Data

```bash
python src/transform.py
```

Expected output:

```text
✅ Asteroid data transformed
✅ CSV file generated
```

---

### Step 3: Create PostgreSQL Table

```bash
python database/create_tables.py
```

Expected output:

```text
✅ Table asteroids created
```

---

### Step 4: Load Data into PostgreSQL

```bash
python database/load_postgres.py
```

Expected output:

```text
✅ Data successfully loaded into PostgreSQL
```

---

### Step 5: Generate Analysis and Visualizations

```bash
python src/analysis.py
```

Expected output:

```text
========== DATASET SUMMARY ==========

Asteroids analysed: 48
Potentially hazardous: 5
Safe asteroids: 43

=====================================

✅ All charts generated in dashboard/assets/
```

---

## 📊 Visualizations

### 1. Top 10 Largest Asteroids

Ranks asteroids by average diameter.

Formula:

```text
Average Diameter =
(diameter_min_m + diameter_max_m) / 2
```

Key Insight:

- Identifies the largest Near-Earth Objects in the dataset.
- Highlights asteroid size variations.

![Top 10 Largest Asteroids](dashboard/assets/top10_largest.png)

---

### 2. Top 10 Closest Asteroids

Ranks asteroids by minimum approach distance to Earth.

Key Insight:

- Identifies the objects that came closest to Earth.
- Useful for understanding proximity risks.

![Top 10 Closest Asteroids](dashboard/assets/top10_closest.png)

---

### 3. Top 10 Fastest Asteroids

Ranks asteroids according to their velocity.

Key Insight:

- Reveals the highest-speed objects.
- Demonstrates large differences in asteroid movement.

![Top 10 Fastest Asteroids](dashboard/assets/top10_velocity.png)

---

### 4. Hazardous vs Non-Hazardous Asteroids

Displays the distribution of asteroids according to NASA's hazard classification.

Key Insight:

- Most observed asteroids are considered safe.
- Only a small fraction are potentially hazardous.

![Hazardous vs Safe Asteroids](dashboard/assets/hazardous_vs_safe.png)

---

## 🗄️ Example SQL Queries

### Top 5 Largest Asteroids

```sql
SELECT
    name,
    ROUND(((diameter_min_m + diameter_max_m)/2)::numeric, 2) AS avg_diameter
FROM asteroids
ORDER BY avg_diameter DESC
LIMIT 5;
```

### Fastest Asteroids

```sql
SELECT
    name,
    ROUND(velocity_kph::numeric, 2) AS velocity
FROM asteroids
ORDER BY velocity DESC
LIMIT 10;
```

### Closest Asteroids

```sql
SELECT
    name,
    ROUND(miss_distance_km::numeric, 2) AS distance
FROM asteroids
ORDER BY miss_distance_km ASC
LIMIT 10;
```

### Potentially Hazardous Asteroids

```sql
SELECT *
FROM asteroids
WHERE hazardous = TRUE;
```

---

## 📈 Key Findings

After processing and analyzing the dataset:

- 48 Near-Earth Asteroids were analyzed.
- 5 asteroids were classified as potentially hazardous.
- 43 asteroids were classified as safe.
- Asteroid velocities ranged from approximately 10,000 km/h to nearly 100,000 km/h.
- Several asteroids exceeded 700 meters in average diameter.
- The closest asteroid approaches occurred within only a few million kilometers of Earth.

---

## 🎯 Skills Demonstrated

### Data Engineering

- API Data Extraction
- ETL Pipeline Development
- Data Cleaning
- Data Transformation
- PostgreSQL Integration
- Database Loading
- SQL Querying

### Data Analysis

- Exploratory Data Analysis (EDA)
- Statistical Summaries
- Data Visualization
- Insight Generation

### Software Engineering

- Project Structure Design
- Git Workflow
- GitHub Repository Management
- Python Best Practices

---

## 🔮 Future Improvements

Potential next steps include:

- Interactive Streamlit Dashboard
- Automated Daily Data Refresh
- Docker Containerization
- Apache Airflow Orchestration
- Historical Asteroid Trend Analysis
- Enhanced Asteroid Risk Scoring

---

## 📜 Data Source

NASA Near Earth Object Web Service (NeoWs)

- API: https://api.nasa.gov/
- Dataset Source: Near-Earth Object (NEO) Program

---

## 👨‍💻 Author

**Alpha Diallo**

Data Analyst | Aspiring Data Engineer

GitHub: https://github.com/Alpha38diallo

---

⭐ If you found this project interesting, feel free to star the repository and connect with me on GitHub.