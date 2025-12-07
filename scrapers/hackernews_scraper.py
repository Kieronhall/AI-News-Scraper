import requests
from typing import List, Dict
from .base_scraper import BaseScraper
import datetime

class HackerNewsScraper(BaseScraper):
    def scrape(self) -> List[Dict[str, str]]:
        # Using Algolia API for better relevance
        url = "https://hn.algolia.com/api/v1/search_by_date?query=artificial+intelligence&tags=story&hitsPerPage=20"
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            news_items = []
            for hit in data.get('hits', []):
                title = hit.get('title')
                url = hit.get('url')
                created_at = hit.get('created_at')
                
                if title and url:
                    news_items.append({
                        'title': title,
                        'url': url,
                        'source': 'Hacker News',
                        'date': created_at
                    })
            
            return news_items

        except Exception as e:
            print(f"Error scraping Hacker News: {e}")
            return []
