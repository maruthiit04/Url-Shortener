import datetime
from app.utils import is_valid_url, generate_short_code
from app.storage import db

def shorten_url(url):
    if not is_valid_url(url):
        return None

    code = generate_short_code()
    db[code] = {
        "url": url,
        "clicks": 0,
        "created_at": datetime.datetime.utcnow()
    }

    return {
        "short_code": code,
        "short_url": f"http://localhost:5000/{code}"
    }

def get_url(code):
    record = db.get(code)
    if record:
        record["clicks"] += 1
        return record["url"]
    return None

def get_stats(code):
    record = db.get(code)
    if record:
        return {
            "url": record["url"],
            "clicks": record["clicks"],
            "created_at": record["created_at"].isoformat()
        }
    return None
