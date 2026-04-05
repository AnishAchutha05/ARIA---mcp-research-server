import re
import json
from datetime import datetime

def sanitize_filename(name: str) -> str:
    """Convert a topic string into a safe filename."""
    return re.sub(r"[^\w\s-]", "", name).strip().replace(" ", "_").lower()

def timestamp() -> str:
    """Return current UTC timestamp as ISO string."""
    return datetime.utcnow().isoformat()

def safe_json_parse(text: str) -> dict | None:
    """Strip markdown fences and parse JSON safely."""
    cleaned = re.sub(r"```json|```", "", text).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return None

def truncate(text: str, max_chars: int = 300) -> str:
    """Truncate text with ellipsis."""
    return text[:max_chars] + "..." if len(text) > max_chars else text
