"""
Test Person 2's module — scraper.py
Run from project root: python tests/test_scraper.py
"""
import sys
sys.path.insert(0, "server")

from tools.scraper import scrape_url

def test_scraper():
    print("Testing scrape_url...")
    result = scrape_url("https://en.wikipedia.org/wiki/Federated_learning")
    assert result["success"] == True, f"Scrape failed: {result['error']}"
    assert len(result["content"]) > 100, "Content too short"
    print(f"✅ scrape_url passed — {len(result['content'])} chars scraped")
    print(f"   Preview: {result['content'][:200]}")

def test_scraper_bad_url():
    print("Testing scrape_url with bad URL...")
    result = scrape_url("https://this-domain-does-not-exist-aria.com")
    assert result["success"] == False, "Should fail gracefully"
    assert result["error"] is not None, "Should have an error message"
    print(f"✅ Bad URL handled gracefully: {result['error'][:80]}")

if __name__ == "__main__":
    test_scraper()
    test_scraper_bad_url()
