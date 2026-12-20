"""Step 3: Draft a deterministic briefing note (with optional OpenAI polish)."""
import os
from dotenv import load_dotenv

load_dotenv()

def draft_brief(summary: dict) -> str:
    base_brief = (
        f"Processed {summary['valid_rows']} valid records out of {summary['raw_rows']} raw rows "
        f"({summary['dropped_rows']} dropped for missing/invalid coordinates). "
        f"Category breakdown: {summary.get('categories', {})}."
    )
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key or api_key == "your_openai_api_key_here":
        return base_brief

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        resp = client.responses.create(
            model=model,
            input=f"Turn these exact GIS stats into a 3-line executive brief without inventing numbers: {base_brief}",
        )
        return resp.output_text.strip() or base_brief
    except Exception:
        return base_brief

if __name__ == "__main__":
    sample_summary = {"raw_rows": 5, "valid_rows": 4, "dropped_rows": 1, "categories": {"flooding": 3, "drainage_block": 1}}
    print(draft_brief(sample_summary))
