from enum import Enum
from pydantic import BaseModel
from typing import List
from datetime import datetime


class SectorEnum(str, Enum):
    pharmaceuticals = "pharmaceuticals"
    technology = "technology"
    agriculture = "agriculture"


class AnalyzeResponse(BaseModel):
    sector: SectorEnum
    generated_at: datetime
    summary: str
    opportunities: List[str]
    risks: List[str]
    markdown_report_path: str
    raw_analysis: str