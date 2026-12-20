# geo-risk-api (Step-by-Step Learning Project)

A FastAPI + GeoPandas + Open-Meteo microservice for checking Abuja coordinates and GeoJSON polygons against flood/drainage zones.

## Setup (using `pip`)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

## Step-by-Step Verification
Run each step on its own before starting the API:
```bash
python steps/step_01_load_spatial_zones.py
python steps/step_02_fetch_weather.py
python steps/step_03_ai_advisory.py
```

## Run the Combined App
```bash
uvicorn final_app:app --reload
```
Open `http://127.0.0.1:8000/docs` and test `/api/v1/risk?lat=9.075&lon=7.470&explain=true`.
