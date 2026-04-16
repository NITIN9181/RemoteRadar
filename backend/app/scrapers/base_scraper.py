"""
Base scraper interface that all scrapers must implement.
Full implementation in Phase 1.
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseScraper(ABC):
    """Abstract base class for all job scrapers."""

    source_name: str = "unknown"

    @abstractmethod
    async def fetch_jobs(self) -> List[Dict[str, Any]]:
        """Fetch raw job listings from source. Returns list of raw dicts."""
        pass

    @abstractmethod
    async def parse_job(self, raw: Dict[str, Any]) -> Dict[str, Any]:
        """Parse a single raw job dict into normalized schema dict."""
        pass

    async def scrape(self) -> List[Dict[str, Any]]:
        """Main entry: fetch + parse all jobs. Override if needed."""
        raw_jobs = await self.fetch_jobs()
        parsed = []
        for raw in raw_jobs:
            try:
                parsed.append(await self.parse_job(raw))
            except Exception as e:
                print(f"[{self.source_name}] Failed to parse job: {e}")
        return parsed
