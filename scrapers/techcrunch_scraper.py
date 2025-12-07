import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from .base_scraper import BaseScraper
import datetime

class TechCrunchScraper(BaseScraper):
    def scrape(self) -> List[Dict[str, str]]:
        url = "https://techcrunch.com/category/artificial-intelligence/"
        try:
            response = requests.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            news_items = []
            # TechCrunch structure changes often, targeting common article tags
            articles = soup.find_all('div', class_='loop-card__content')
            
            if not articles:
                 # Fallback for different layout
                 articles = soup.find_all('article')

            for article in articles:
                title_tag = article.find('h3', class_='loop-card__title')
                if not title_tag:
                    title_tag = article.find('h2') # Fallback
                
                if title_tag and title_tag.a:
                    title = title_tag.a.get_text(strip=True)
                    link = title_tag.a['href']
                    
                    # Try to find date
                    date_tag = article.find('time')
                    date = date_tag['datetime'] if date_tag else datetime.date.today().isoformat()

                    news_items.append({
                        'title': title,
                        'url': link,
                        'source': 'TechCrunch AI',
                        'date': date
                    })
            
            return news_items

        except Exception as e:
            print(f"Error scraping TechCrunch: {e}")
            return []
