"""Step 3: Optional LLM summary with deterministic fallback."""
import os
from dotenv import load_dotenv

load_dotenv()

def generate_advisory(zone_name: str, risk_level: str, rain_mm: float | None) -> str:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    fallback = (
        f"Location is nearest to {zone_name} with {risk_level} spatial risk "
        f"and recorded rainfall of {rain_mm if rain_mm is not None else 'N/A'} mm."
    )
    if not api_key or api_key == "your_openai_api_key_here":
        return fallback

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        response = client.responses.create(
            model=model,
            input=(
                f"Write a concise 2-sentence early-warning advisory based strictly on: "
                f"zone={zone_name}, risk_level={risk_level}, rain_mm={rain_mm}."
            ),
        )
        return response.output_text.strip() or fallback
    except Exception:
        return fallback

if __name__ == "__main__":
    print(generate_advisory("Jabi Lake & Floodplain Buffer", "HIGH", 14.2))
