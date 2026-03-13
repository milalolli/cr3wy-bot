import feedparser
import urllib.parse
from datetime import datetime

# Google News RSS URL
GNEWS_URL = "https://news.google.com/rss/search?q={query}&hl=en-GB&gl=GB&ceid=GB:en"

def fetch_london_ai_events(limit=5):
    """
    Fetches AI events in London from Luma, Eventbrite, and Meetup via Google News RSS search.
    Returns a list of dictionaries with title, link, and id.
    """
    # Query: "London" AND ("AI" OR "Artificial Intelligence") AND (site:lu.ma OR site:eventbrite.co.uk OR site:meetup.com)
    raw_query = '"London" ("AI" OR "Artificial Intelligence" OR "Machine Learning") (site:lu.ma OR site:eventbrite.co.uk OR site:eventbrite.com OR site:meetup.com)'
    encoded_query = urllib.parse.quote(raw_query)
    
    feed_url = GNEWS_URL.format(query=encoded_query)
    feed = feedparser.parse(feed_url)
    
    events = []
    
    for entry in feed.entries[:limit]:
        title = entry.title
        link = entry.link
        item_id = link
        
        if " - " in title:
            title = title.rsplit(" - ", 1)[0]
            
        events.append({
            "id": item_id,
            "title": f"🎉 {title}",
            "link": link,
            "published": entry.published if hasattr(entry, 'published') else datetime.now().isoformat()
        })
        
    return events

if __name__ == "__main__":
    # Test
    evts = fetch_london_ai_events(2)
    for e in evts:
        print(f"Event: {e['title']}\nLink: {e['link']}\n")
