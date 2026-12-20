"""Combined FastAPI application for geojson-ai-brief.
Run with: uvicorn final_app:app --reload
"""
import uuid
from pathlib import Path
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse

from steps.step_01_clean_spatial_csv import clean_incidents_csv
from steps.step_02_render_map import render_incident_map, OUTPUT_DIR
from steps.step_03_generate_brief import draft_brief

app = FastAPI(title="GeoJSON AI Brief", version="1.0.0")

@app.post("/api/v1/brief")
async def create_brief(file: UploadFile = File(...)):
    content = await file.read()
    try:
        gdf, summary = clean_incidents_csv(content)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"CSV processing failed: {exc}")

    job_id = uuid.uuid4().hex[:8]
    map_path = render_incident_map(gdf, job_id=job_id)
    brief = draft_brief(summary)
    return {
        "job_id": job_id,
        "summary": summary,
        "brief": brief,
        "map_endpoint": f"/api/v1/map/{job_id}",
        "saved_map": str(map_path),
    }

@app.get("/api/v1/map/{job_id}")
def get_map(job_id: str):
    map_path = OUTPUT_DIR / f"{job_id}_map.png"
    if not map_path.exists():
        raise HTTPException(status_code=404, detail="Map not found")
    return FileResponse(map_path, media_type="image/png")
