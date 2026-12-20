"""Step 2: Render a static PNG map from a GeoDataFrame."""
from pathlib import Path
import matplotlib.pyplot as plt
import geopandas as gpd

from step_01_clean_spatial_csv import SAMPLE_CSV, clean_incidents_csv

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"

def render_incident_map(gdf: gpd.GeoDataFrame, job_id: str = "sample") -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / f"{job_id}_map.png"

    fig, ax = plt.subplots(figsize=(7, 5))
    gdf.plot(ax=ax, column="severity", legend=True, markersize=80)
    ax.set_title(f"Incident Spatial Distribution ({job_id})")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path

if __name__ == "__main__":
    gdf, _ = clean_incidents_csv(SAMPLE_CSV.read_bytes())
    path = render_incident_map(gdf, job_id="step2_test")
    print("Saved map to:", path)
