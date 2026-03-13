import os
import asyncio
from telegram import Bot
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

async def send_message(text: str, parse_mode='HTML'):
    """
    Sends a message to the configured Telegram chat.
    Returns True if successful, False otherwise.
    """
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Telegram credentials missing. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID.")
        return False
        
    try:
        bot = Bot(token=TELEGRAM_BOT_TOKEN)
        await bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=text, parse_mode=parse_mode, disable_web_page_preview=False)
        return True
    except Exception as e:
        print(f"Error sending message to Telegram: {e}")
        return False

def format_news_message(news_item):
    """Formats a news item into a clean Telegram message."""
    return f"📰 <b>Top AI News</b>\n\n{news_item['title']}\n\n👉 <a href='{news_item['link']}'>Read More</a>"

def format_event_message(event_item):
    """Formats an event item into a clean Telegram message."""
    return f"📅 <b>Upcoming London AI Event</b>\n\n{event_item['title']}\n\n🎟 <a href='{event_item['link']}'>Event Link</a>"
