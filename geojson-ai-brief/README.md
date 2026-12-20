# geojson-ai-brief (Step-by-Step Learning Project)

Turns raw incident CSVs into cleaned GeoDataFrames, PNG maps, and executive briefing notes.

## Setup (using `pip`)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

## Step-by-Step Verification
```bash
python steps/step_01_clean_spatial_csv.py
python steps/step_02_render_map.py
python steps/step_03_generate_brief.py
```

## Run the Combined App
```bash
uvicorn final_app:app --reload
```
Upload `sample_data/incidents_sample.csv` to `POST /api/v1/brief` via `http://127.0.0.1:8000/docs`.
