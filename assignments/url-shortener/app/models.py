from datetime import datetime

# In-memory storage
url_store = {}  # short_code -> { original_url, clicks, created_at }

def save_url(short_code, original_url):
    url_store[short_code] = {
        "url": original_url,
        "clicks": 0,
        "created_at": datetime.utcnow().isoformat()
    }

def get_url(short_code):
    return url_store.get(short_code)

def increment_click(short_code):
    if short_code in url_store:
        url_store[short_code]['clicks'] += 1

def get_stats(short_code):
    return url_store.get(short_code)
