import time
import asyncio
from database import has_been_sent, mark_as_sent
from news_scraper import fetch_top_ai_news
from events_scraper import fetch_london_ai_events
from telegram_bot import send_message, format_news_message, format_event_message

async def main():
    print("🤖 CR3WY Bot started...")
    total_posted = 0
    MAX_POSTS = 3 # We limit to 3 posts per run to prevent spam!
    
    # 1. Fetch Events FIRST (higher priority for sharing)
    events = fetch_london_ai_events(limit=10)
    for event in events:
        if total_posted >= MAX_POSTS:
            break
            
        print(f"Checking Event: {event['title']}")
        if not has_been_sent(event['id']):
            msg = format_event_message(event)
            success = await send_message(msg)
            if success:
                mark_as_sent(event['id'], "event")
                total_posted += 1
                time.sleep(2) # Sleep shortly between messages to avoid rate limits
                
    # 2. Fetch News if we haven't hit the limit
    if total_posted < MAX_POSTS:
        news_items = fetch_top_ai_news(limit=10)
        for news in news_items:
            if total_posted >= MAX_POSTS:
                break
                
            print(f"Checking News: {news['title']}")
            if not has_been_sent(news['id']):
                msg = format_news_message(news)
                success = await send_message(msg)
                if success:
                    mark_as_sent(news['id'], "news")
                    total_posted += 1
                    time.sleep(2)

    print(f"✅ CR3WY Bot finished. Posted {total_posted} new items.")

if __name__ == "__main__":
    asyncio.run(main())
