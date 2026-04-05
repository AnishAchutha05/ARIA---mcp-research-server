"""
Test Person 1's module — search.py
Run from project root: python tests/test_search.py
"""
import sys
sys.path.insert(0, "server")

from tools.search import search_web

def test_search():
    print("Testing search_web...")
    results = search_web("federated learning in healthcare", max_results=3)
    assert isinstance(results, list), "Result should be a list"
    assert len(results) > 0, "Should return at least 1 result"
    assert all(k in results[0] for k in ["title", "url", "snippet"]), "Each result needs title, url, snippet"
    print(f"✅ search_web passed — got {len(results)} results")
    for r in results:
        print(f"   → {r['title'][:60]} | {r['url']}")

if __name__ == "__main__":
    test_search()
