from fastapi import APIRouter, Depends
from app.models import SectorEnum, AnalyzeResponse
from app.auth import get_current_user
from app.services.search_service import fetch_market_news
from app.services.ai import analyze_market
from app.services.report import generate_markdown
from datetime import datetime

router = APIRouter(
    prefix="/analyze",
    tags=["Analysis"]
)


@router.get("/{sector}", response_model=AnalyzeResponse)
async def analyze_sector(
    sector: SectorEnum,
    user: dict = Depends(get_current_user)
):
    news = await fetch_market_news(sector.value)
    analysis = await analyze_market(sector.value, news)

    markdown_path = generate_markdown(
        sector.value,
        analysis["summary"],
        analysis.get("opportunities", []),
        analysis.get("risks", [])
    )

    return {
        "sector": sector,
        "generated_at": datetime.utcnow(),
        "summary": analysis["summary"],
        "opportunities": analysis.get("opportunities", []),
        "risks": analysis.get("risks", []),
        "markdown_report_path": markdown_path
    }