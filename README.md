# GeoRisk API

> Turn any latitude and longitude into an instant, structured natural-hazard risk assessment.

GeoRisk API is a REST service that takes a geographic coordinate and returns the natural-hazard risk profile of that location: earthquake (seismic), landslide, wind, cyclone and flood risk. It replaces slow, manual map lookups with a single authenticated HTTP request that returns clean JSON.

---

## Table of Contents
jlong83@uwo.ca
1. [The Problem](#the-problem)
2. [The Solution](#the-solution)
3. [Who Is This For?](#who-is-this-for)
4. [Key Features](#key-features)
5. [How It Works](#how-it-works)
6. [API Reference](#api-reference)
7. [Risk Categories Explained](#risk-categories-explained)
8. [Getting Started](#getting-started)
9. [Usage Examples](#usage-examples)
10. [Error Handling](#error-handling)
11. [Project Structure](#project-structure)
12. [Tech Stack](#tech-stack)
13. [Limitations](#limitations)
14. [Roadmap](#roadmap)
15. [Contributing](#contributing)
16. [License](#license)

---

## The Problem

Before buying land, insuring a property, approving a development, or planning a delivery route, one question comes first: **what natural hazards threaten this location?**

Answering it today is painful:

- **Data is scattered.** Seismic zone maps, landslide susceptibility atlases, wind-hazard maps and cyclone records are published by different agencies in different formats, often as static PDFs or map images.
- **Manual lookups are slow.** An analyst may spend hours reading maps for a single parcel, and that does not scale to hundreds or thousands of sites.
- **Results are inconsistent.** Different people read the same map differently, and categories are not standardised across sources.
- **Risk is discovered too late.** A hazard found after purchase or construction can cost far more than one found at the start.

## The Solution

GeoRisk API combines these hazard datasets behind **one endpoint**. Send a latitude and longitude, and get back a consistent, machine-readable risk profile in milliseconds.

| Before | With GeoRisk API |
|---|---|
| Hours of manual map reading per site | One API call per site |
| Multiple sources and formats | One unified JSON response |
| Subjective interpretation | Standardised risk categories |
| Hard to scale or automate | Easy to batch, script and integrate |

## Who Is This For?

### For organisations

| Sector | How GeoRisk API helps |
|---|---|
| **Real estate and property development** | Screen land parcels for feasibility and compliance before acquisition. Reject high-risk sites early and plan structural design for known hazards. |
| **Insurance** | Support underwriting and premium pricing with objective, location-based hazard data. Assess portfolio exposure at scale. |
| **Urban planning and government** | Inform zoning decisions, building codes and disaster-preparedness planning. |
| **Logistics and supply chain** | Evaluate warehouse and route exposure to cyclones, floods and landslides. |
| **Risk analysis and consulting** | Add automated hazard screening to due-diligence reports. |

### For developers

- A simple, predictable REST interface.
- Authentication with a single header.
- Plain JSON output that drops into dashboards, spreadsheets, GIS tools and internal systems.

## Key Features

- **Instant risk assessment** of any land parcel from coordinates alone.
- **Multi-hazard coverage** in a single response: seismic, landslide, wind, cyclone and flood. **[VERIFY]**
- **Standardised categories** that are easy to filter, compare and rank.
- **API-key authentication** to protect access and control usage.
- **Language-agnostic.** It works with anything that can make an HTTP request (cURL, Python, JavaScript, Excel Power Query and more).
- **Compliance and feasibility support** for property developers.

## How It Works

```
 ┌──────────────┐     GET /api/?latitude=..&longitude=..      ┌───────────────┐
 │  Your app /  │ ───────────────────────────────────────────▶│  GeoRisk API  │
 │   script     │          Header: Access-key                 │               │
 └──────────────┘                                             │ 1. Validate   │
        ▲                                                     │    API key    │
        │                                                     │ 2. Validate   │
        │             JSON risk profile                       │    coordinates│
        └─────────────────────────────────────────────────────│ 3. Look up    │
                                                              │    hazard     │
                                                              │    datasets   │
                                                              │ 4. Return     │
                                                              │    result     │
                                                              └───────────────┘
```

1. The client sends a `GET` request with a latitude and longitude and an `Access-key` header.
2. The API validates the key and the coordinates.
3. The location is matched against hazard zone datasets (seismic, landslide, wind, cyclone, flood).

## API Reference

### Endpoint

```
GET {base_url}/api/?latitude=<float>&longitude=<float>
```

### Headers

| Header | Value | Required | Description |
|---|---|---|---|
| `Access-key` | `your-api-key-here` | Yes | Authenticates the request |

### Query Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `latitude` | float | Yes | Latitude in decimal degrees (-90 to 90) |
| `longitude` | float | Yes | Longitude in decimal degrees (-180 to 180) |

### Response Fields

| Field | Type | Possible values |
|---|---|---|
| `SeismicZone` | string | `Zone_2-Low_Damage_Risk`, `Zone_3-Moderate_Damage_Risk`, `Zone_4-High_Damage_Risk`, `Zone_5-Very_High_Damage_Risk` |
| `LandSlideZone` | string | `Very_Low_Risk`, `Low_Risk`, `Medium_Risk`, `High_Risk`, `Very_High_Risk` |
| `WindHazardZone` | string | `Low_Damage_Risk`, `Moderate_Damage_Risk_Zone-B`, `Moderate_Damage_Risk_Zone-A`, `High_Damage_Risk`, `Very_High_Damage_Risk_Zone-B`, `Very_High_Damage_Risk_Zone-A` |
| `CycloneRiskLevel` | string | `Cyclonic_Storm`, `Severe_Cyclonic_Storm`, `Very_Severe_Cyclonic_Storm`, and higher categories
| Flood risk field | string | Includes `no_flood_risk`
### Example Response

```json
{
  "SeismicZone": "Zone_2-Low_Damage_Risk",
  "LandSlideZone": "Very_Low_Risk",
  "WindHazardZone": "Moderate_Damage_Risk_Zone-B",
  "CycloneRiskLevel": "Cyclonic_Storm",
  "FloodRisk": "no_flood_risk"
}
```

> The values above are illustrative. Match the field names to your real output. 

## Risk Categories Explained

| Hazard | What it measures | Why it matters |
|---|---|---|
| **Seismic zone** | Likelihood and severity of earthquake shaking. Higher zone numbers mean greater risk. | Determines structural design requirements and insurance cost. |
| **Landslide zone** | Susceptibility of the terrain to slope failure. | Critical for hillside construction, roads and settlements. |
| **Wind hazard zone** | Expected damage from high-speed winds. | Affects roofing, cladding and structural wind-load design. |
| **Cyclone risk level** | Exposure to cyclonic storms, graded by severity. | Important for coastal developments, ports and logistics. |
| **Flood risk** | Whether the location is prone to flooding. | Influences site selection, drainage design and insurance. |

The zone names suggest classification schemes used in India (seismic Zones 2 to 5 and the cyclone grades of the national weather agency). The example coordinates in the docs are in Bengaluru.
### Prerequisites

-  Python 3.12 (or Node.js 18+), depending on the implementation
- `pip` / `npm`
- An API key

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/devdrewski/geo-risk-api.git
cd geo-risk-api

# 2. Create and activate a virtual environment (Python example)
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```env
API_KEY=your-secret-api-key
# Add any other settings, such as database URL or data file paths [VERIFY]
```

> Never commit `.env` or real API keys to Git. Make sure `.env` is listed in `.gitignore`.

### Run the Server

```bash
# [VERIFY: replace with your real start command]
uvicorn main:app --reload
```

The API is now available at `http://localhost:8000`.

## Usage Examples

### cURL

```bash
curl -X GET "http://localhost:8000/api/?latitude=12.9716&longitude=77.5946" \
  -H "Access-key: your-api-key"
```

### Python

```python
import requests

url = "http://localhost:8000/api/"
headers = {"Access-key": "your-api-key"}
params = {"latitude": 12.9716, "longitude": 77.5946}

response = requests.get(url, headers=headers, params=params)
print(response.json())
```

### JavaScript

```javascript
const res = await fetch(
  "http://localhost:8000/api/?latitude=12.9716&longitude=77.5946",
  { headers: { "Access-key": "your-api-key" } }
);
console.log(await res.json());
```

### Example: Screening Multiple Sites

```python
sites = {
    "Plot A": (12.9716, 77.5946),
    "Plot B": (19.0760, 72.8777),
}

for name, (lat, lon) in sites.items():
    r = requests.get(url, headers=headers, params={"latitude": lat, "longitude": lon})
    print(name, r.json())
```



| Status | Meaning | Typical cause |
|---|---|---|
| `200 OK` | Success | Valid request |
| `400 Bad Request` | Invalid input | Missing or out-of-range latitude/longitude |
| `401 Unauthorized` | Authentication failed | Missing or invalid `Access-key` header |
| `404 Not Found` | No data | Coordinates outside supported regions |
| `429 Too Many Requests` | Rate limit hit | Too many calls in a short time |
| `500 Internal Server Error` | Server problem | Unexpected failure; check logs |

## Project Structure

```
geo-risk-api/
├── 
├── requirements.txt
├── .env.example
└── README.md
```

## Tech Stack

- **Language / framework:** Python and FastAPI]
- **Data layer:** GeoJSON/shapefiles, PostGIS, SQLite]
- **Authentication:** API key via request header

## Limitations

Please read before relying on the output for decisions:

- **Screening tool, not a survey.** Results give a regional hazard classification. They do not replace a site-specific geotechnical, structural or hydrological assessment by a qualified professional.
- **Coverage is limited to supported regions.** 
- **Data resolution.** Zone maps are coarse. Two nearby points may share a category even if local conditions differ.
- **Static data.** Hazard zones reflect the datasets at build time and may not capture recent changes, such as new flood events or updated building codes.

## Roadmap

- [ ] Add more hazards (wildfire, drought, heat)
- [ ] Batch endpoint for multiple coordinates in one request
- [ ] Numeric risk scores alongside categories
- [ ] Address search (geocoding) in addition to coordinates
- [ ] Interactive demo or map interface
- [ ] Rate limiting and usage analytics

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request.



## Author

Built by [devdrewski](https://github.com/devdrewski).
