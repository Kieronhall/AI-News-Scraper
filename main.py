import json
import datetime
from scrapers.techcrunch_scraper import TechCrunchScraper
from scrapers.hackernews_scraper import HackerNewsScraper

def main():
    print("Starting AI News Scraper...")
    
    scrapers = [
        TechCrunchScraper(),
        HackerNewsScraper()
    ]
    
    all_news = []
    
    for scraper in scrapers:
        source_name = scraper.__class__.__name__
        print(f"Scraping {source_name}...")
        try:
            news = scraper.scrape()
            print(f"Found {len(news)} items from {source_name}.")
            all_news.extend(news)
        except Exception as e:
            print(f"Error scraping {source_name}: {e}")
    
    # Sort by date (newest first)
    all_news.sort(key=lambda x: x.get('date', ''), reverse=True)
    
    # Save to JSON
    with open('news_output.json', 'w', encoding='utf-8') as f:
        json.dump(all_news, f, indent=4, ensure_ascii=False)
    print("Saved news to news_output.json")
    
    # Generate Markdown Summary
    generate_markdown(all_news)
    print("Saved summary to news_summary.md")

    # Generate HTML
    generate_html(all_news)
    print("Saved HTML to index.html")

def generate_markdown(news_items):
    today = datetime.date.today().isoformat()
    md_content = f"# AI News Summary - {today}\n\n"
    
    if not news_items:
        md_content += "No news found today.\n"
    else:
        for item in news_items:
            title = item.get('title', 'No Title')
            url = item.get('url', '#')
            source = item.get('source', 'Unknown Source')
            date = item.get('date', 'Unknown Date')
            
            md_content += f"- **[{title}]({url})**\n"
            md_content += f"  - *Source: {source} | Date: {date}*\n\n"
            
    with open('news_summary.md', 'w', encoding='utf-8') as f:
        f.write(md_content)

def generate_html(news_items):
    today = datetime.date.today().isoformat()
    
    html_start = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>AI News Aggregator</title>
        <style>
            :root {{
                --bg-color: #121212;
                --card-bg: #1e1e1e;
                --text-primary: #e0e0e0;
                --text-secondary: #a0a0a0;
                --accent: #bb86fc;
                --hover-bg: #2c2c2c;
            }}
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: var(--bg-color);
                color: var(--text-primary);
                margin: 0;
                padding: 20px;
                line-height: 1.6;
            }}
            .container {{
                max_width: 1200px;
                margin: 0 auto;
            }}
            header {{
                text-align: center;
                margin-bottom: 40px;
                padding: 20px 0;
                border-bottom: 1px solid #333;
            }}
            h1 {{
                font-size: 2.5rem;
                margin: 0;
                color: var(--accent);
            }}
            .date {{
                color: var(--text-secondary);
                font-size: 1.1rem;
            }}
            .grid {{
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
                gap: 20px;
            }}
            .card {{
                background-color: var(--card-bg);
                border-radius: 12px;
                padding: 20px;
                transition: transform 0.2s, background-color 0.2s;
                box-shadow: 0 4px 6px rgba(0,0,0,0.3);
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                text-decoration: none;
                color: inherit;
                border: 1px solid transparent;
            }}
            .card:hover {{
                transform: translateY(-5px);
                background-color: var(--hover-bg);
                border-color: var(--accent);
            }}
            .card-title {{
                font-size: 1.2rem;
                margin: 0 0 10px 0;
                font-weight: 600;
                color: var(--text-primary);
            }}
            .card-meta {{
                font-size: 0.85rem;
                color: var(--text-secondary);
                margin-top: 15px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}
            .source-tag {{
                background-color: #333;
                padding: 4px 8px;
                border-radius: 4px;
                font-weight: 500;
            }}
            footer {{
                text-align: center;
                margin-top: 50px;
                color: var(--text-secondary);
                font-size: 0.9rem;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>AI News Aggregator</h1>
                <p class="date">Latest updates as of {today}</p>
            </header>
            <div class="grid">
    """
    
    html_items = ""
    for item in news_items:
        title = item.get('title', 'No Title')
        url = item.get('url', '#')
        source = item.get('source', 'Unknown')
        date = item.get('date', '')
        
        html_items += f"""
                <a href="{url}" target="_blank" class="card">
                    <div>
                        <h2 class="card-title">{title}</h2>
                    </div>
                    <div class="card-meta">
                        <span class="source-tag">{source}</span>
                        <span>{date}</span>
                    </div>
                </a>
        """
        
    html_end = """
            </div>
            <footer>
                <p>Generated by AI News Scraper</p>
            </footer>
        </div>
    </body>
    </html>
    """
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html_start + html_items + html_end)

if __name__ == "__main__":
    main()
