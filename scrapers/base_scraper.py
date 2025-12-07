from abc import ABC, abstractmethod
from typing import List, Dict

class BaseScraper(ABC):
    """
    Abstract base class for all news scrapers.
    """

    @abstractmethod
    def scrape(self) -> List[Dict[str, str]]:
        """
        Scrapes the source and returns a list of news items.
        Each item should be a dictionary with keys: 'title', 'url', 'source', 'date' (optional).
        """
        pass
