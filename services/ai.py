from google import genai
import os
from app.utils.logger import get_logger

logger = get_logger(__name__)

GEMINI_API_KEY = os.getenv("AIzaSyCIS7pAzs3dVoe4a_DKWF3R6IxA1ye21P4")

client = genai.Client(api_key=GEMINI_API_KEY)

async def analyze_market(sector: str, news: list[str]) -> dict:
    try:
        prompt = f"""
Analyze the Indian {sector} sector using the following news:

{chr(10).join(news)}

Return:
- Summary
- Opportunities (bullet points)
- Risks (bullet points)
"""

        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        text = response.text

        return {
            "summary": text[:300],
            "raw_analysis": text
        }

    except Exception as e:
        logger.error("Gemini analysis failed", exc_info=True)
        raise RuntimeError("AI analysis failed") from e
    return {}