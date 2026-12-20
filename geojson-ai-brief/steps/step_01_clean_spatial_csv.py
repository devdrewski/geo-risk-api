"""Step 1: Clean raw CSV coordinates and build a GeoDataFrame."""
from pathlib import Path
import io
import pandas as pd
import geopandas as gpd

SAMPLE_CSV = Path(__file__).resolve().parent.parent / "sample_data" / "incidents_sample.csv"

def clean_incidents_csv(csv_bytes: bytes) -> tuple[gpd.GeoDataFrame, dict]:
    df = pd.read_csv(io.BytesIO(csv_bytes))
    raw_rows = len(df)
    df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
    df["lon"] = pd.to_numeric(df["lon"], errors="coerce")
    cleaned = df.dropna(subset=["lat", "lon"]).copy()
    dropped_rows = raw_rows - len(cleaned)

    gdf = gpd.GeoDataFrame(
        cleaned,
        geometry=gpd.points_from_xy(cleaned["lon"], cleaned["lat"]),
        crs="EPSG:4326",
    )
    summary = {
        "raw_rows": raw_rows,
        "valid_rows": len(gdf),
        "dropped_rows": dropped_rows,
        "categories": gdf["category"].value_counts().to_dict() if "category" in gdf.columns else {},
    }
    return gdf, summary

if __name__ == "__main__":
    gdf, summary = clean_incidents_csv(SAMPLE_CSV.read_bytes())
    print("Summary:", summary)
    print(gdf[["id", "category", "severity", "geometry"]])
