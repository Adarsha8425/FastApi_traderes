import asyncio
from duckduckgo_search import DDGS

async def fetch_market_news(sector: str):
    def run():
        with DDGS() as ddgs:
            results = ddgs.text(
                f"Indian {sector} sector market news",
                max_results=5
            )
            return list(results)

    return await asyncio.to_thread(run)
