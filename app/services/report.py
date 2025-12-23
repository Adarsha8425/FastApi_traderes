from pathlib import Path
from datetime import datetime

REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)

def generate_markdown(
    sector: str,
    summary: str,
    opportunities: list[str],
    risks: list[str]
) -> str:
    date_str = datetime.utcnow().strftime("%Y-%m-%d")
    filename = f"{sector}_{date_str}.md"
    filepath = REPORTS_DIR / filename

    content = f"""# Trade Opportunities Report – {sector.title()} Sector (India)

**Generated on:** {date_str}

---

## 📊 Market Summary
{summary}

---

## 🚀 Key Opportunities
{chr(10).join(f"- {o}" for o in opportunities)}

---

## ⚠️ Risks
{chr(10).join(f"- {r}" for r in risks)}

---

## 📌 Disclaimer
This report is AI-generated using public market data and is not financial advice.
"""

    filepath.write_text(content, encoding="utf-8")

    return str(filepath)
