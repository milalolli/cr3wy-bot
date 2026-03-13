import feedparser
from bs4 import BeautifulSoup
import urllib.parse
from datetime import datetime

# Google News RSS URL for specific search queries
GNEWS_URL = "https://news.google.com/rss/search?q={query}&hl=en-GB&gl=GB&ceid=GB:en"

def fetch_top_ai_news(limit=5):
    """
    Fetches top AI news from X/Twitter discussing: AI, Claude, OpenAI, Gemini, Google Labs.
    Returns a list of dictionaries with title, link, and id.
    """
    # Query: site:twitter.com OR site:x.com "AI" OR "Claude" OR "OpenAI" OR "Gemini" OR "Google Labs"
    raw_query = 'site:x.com OR site:twitter.com ("AI" OR "Claude" OR "OpenAI" OR "Gemini" OR "Google Labs")'
    encoded_query = urllib.parse.quote(raw_query)
    
    feed_url = GNEWS_URL.format(query=encoded_query)
    feed = feedparser.parse(feed_url)
    
    news_items = []
    
    for entry in feed.entries[:limit]:
        title = entry.title
        link = entry.link
        # Use link as unique ID
        item_id = link
        
        # Google News titles usually have ' - Source Name' at the end, we can try to clean it
        if " - " in title:
            title = title.rsplit(" - ", 1)[0]
            
        news_items.append({
            "id": item_id,
            "title": title,
            "link": link,
            "published": entry.published if hasattr(entry, 'published') else datetime.now().isoformat()
        })
        
    return news_items

if __name__ == "__main__":
    # Test
    news = fetch_top_ai_news(2)
    for n in news:
        print(f"News: {n['title']}\nLink: {n['link']}\n")
