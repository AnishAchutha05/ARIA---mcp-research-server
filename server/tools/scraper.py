import httpx
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ARIA-Research-Bot/1.0)"
}

def scrape_url(url: str, max_chars: int = 8000) -> dict:
    """
    Fetch a URL and extract clean text.
    Returns {url, content, success, error}.
    """
    try:
        response = httpx.get(url, headers=HEADERS, timeout=10, follow_redirects=True)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        content_tag = (
            soup.find("article") or
            soup.find("main") or
            soup.find("div", class_=lambda c: c and "content" in c.lower()) or
            soup.body
        )

        if not content_tag:
            return {"url": url, "content": "", "success": False, "error": "No content found"}

        text = content_tag.get_text(separator="\n", strip=True)
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        clean_text = "\n".join(lines)

        return {
            "url": url,
            "content": clean_text[:max_chars],
            "success": True,
            "error": None
        }

    except Exception as e:
        return {
            "url": url,
            "content": "",
            "success": False,
            "error": str(e)
        }
