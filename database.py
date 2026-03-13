import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

# Initialize Supabase client
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if SUPABASE_URL and SUPABASE_KEY:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
else:
    supabase = None
    print("WARNING: Supabase credentials not found. Duplicate prevention will not work.")

def has_been_sent(item_id: str) -> bool:
    """Check if an item ID has already been sent to Telegram."""
    if not supabase:
        return False
        
    try:
        response = supabase.table("sent_items").select("*").eq("item_id", item_id).execute()
        return len(response.data) > 0
    except Exception as e:
        print(f"Error checking Supabase: {e}")
        return False

def mark_as_sent(item_id: str, item_type: str = "unknown"):
    """Mark an item as sent in the database."""
    if not supabase:
        return
        
    try:
        supabase.table("sent_items").insert({
            "item_id": item_id,
            "item_type": item_type
        }).execute()
        print(f"Marked {item_id} as sent.")
    except Exception as e:
        print(f"Error inserting into Supabase: {e}")
