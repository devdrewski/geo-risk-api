"""Combined FastAPI application for geo-risk-api.
Run with: uvicorn final_app:app --reload
"""
import json
from fastapi import FastAPI, File, UploadFile, HTTPException
from pydantic import BaseModel
import geopandas as gpd

from steps.step_01_load_spatial_zones import check_point_risk
from steps.step_02_fetch_weather import fetch_weather
from steps.step_03_ai_advisory import generate_advisory

app = FastAPI(title="Geo Risk API", version="1.0.0")

class RiskResponse(BaseModel):
    lat: float
    lon: float
    spatial: dict
    weather: dict
    advisory: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/v1/risk", response_model=RiskResponse)
def get_risk(lat: float, lon: float, explain: bool = False):
    spatial = check_point_risk(lat, lon)
    weather = fetch_weather(lat, lon)
    rain = weather.get("rain_mm")
    advisory = (
        generate_advisory(spatial["zone_name"], spatial["risk_level"], rain)
        if explain
        else f"Risk level: {spatial['risk_level']} ({spatial['zone_name']})."
    )
    return RiskResponse(lat=lat, lon=lon, spatial=spatial, weather=weather, advisory=advisory)

@app.post("/api/v1/analyze-geojson")
async def analyze_geojson(file: UploadFile = File(...)):
    try:
        raw = await file.read()
        payload = json.loads(raw.decode("utf-8"))
        gdf = gpd.GeoDataFrame.from_features(payload["features"], crs="EPSG:4326")
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid GeoJSON: {exc}")

    # Project to UTM Zone 32N (EPSG:32632) for Nigeria area calculation in sq km
    gdf_proj = gdf.to_crs("EPSG:32632")
    total_area_sq_km = float(gdf_proj.geometry.area.sum() / 1_000_000)
    return {
        "feature_count": len(gdf),
        "total_area_sq_km": round(total_area_sq_km, 4),
    }
