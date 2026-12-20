"""Step 1: Load Abuja GeoJSON zones and test a point-in-polygon check."""
from pathlib import Path
import geopandas as gpd
from shapely.geometry import Point

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "abuja_zones.geojson"

def check_point_risk(lat: float, lon: float) -> dict:
    gdf = gpd.read_file(DATA_PATH)
    point = Point(lon, lat)  # GeoJSON/Shapely uses (lon, lat)
    matches = gdf[gdf.contains(point)]
    if not matches.empty:
        row = matches.iloc[0]
        return {"in_zone": True, "zone_name": row["zone_name"], "risk_level": row["risk_level"]}
    # Fallback: nearest zone in degrees (simple learning check)
    distances = gdf.geometry.distance(point)
    nearest_idx = distances.idxmin()
    nearest_row = gdf.loc[nearest_idx]
    return {
        "in_zone": False,
        "zone_name": nearest_row["zone_name"],
        "risk_level": "LOW",
        "approx_deg_distance": round(float(distances.loc[nearest_idx]), 4),
    }

if __name__ == "__main__":
    print("Test 1 (inside Wuse II):", check_point_risk(9.075, 7.470))
    print("Test 2 (outside zones):", check_point_risk(9.020, 7.520))
