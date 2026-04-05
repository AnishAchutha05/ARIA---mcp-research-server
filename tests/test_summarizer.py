"""
Test Person 3's module — summarizer.py
Run from project root: python tests/test_summarizer.py
"""
import sys
sys.path.insert(0, "server")

from tools.summarizer import summarize_source, synthesize_research

FAKE_CONTENT = """
Federated learning is a machine learning approach where a model is trained
across multiple devices or servers without sharing raw data.
This preserves privacy while still enabling collaborative learning.
Key challenges include communication overhead and non-IID data distribution.
Recent work has shown promise in healthcare applications where patient data
cannot leave hospital systems due to regulatory constraints.
"""

FAKE_SUMMARIES = [
    {
        "url": "http://a.com",
        "summary": "FL preserves privacy by keeping data local.",
        "key_concepts": ["privacy", "distributed training", "gradient aggregation"],
        "claims": ["FL reduces data exposure risk"],
        "gaps": ["Requires high communication bandwidth"]
    },
    {
        "url": "http://b.com",
        "summary": "FL has significant communication overhead.",
        "key_concepts": ["communication overhead", "model compression", "bandwidth"],
        "claims": ["Communication is the primary bottleneck"],
        "gaps": ["Non-IID data degrades model quality"]
    }
]

def test_summarize_source():
    print("Testing summarize_source...")
    result = summarize_source("http://test.com", FAKE_CONTENT, "federated learning")
    assert "summary" in result, "Missing summary"
    assert "key_concepts" in result, "Missing key_concepts"
    assert "claims" in result, "Missing claims"
    assert "gaps" in result, "Missing gaps"
    print(f"✅ summarize_source passed")
    print(f"   Summary: {result['summary']}")
    print(f"   Concepts: {result['key_concepts']}")

def test_synthesize_research():
    print("Testing synthesize_research...")
    brief = synthesize_research("federated learning", FAKE_SUMMARIES)
    assert len(brief) > 100, "Brief too short"
    print(f"✅ synthesize_research passed — {len(brief)} chars")
    print(f"   Preview: {brief[:300]}")

def test_short_content():
    print("Testing summarize_source with short content...")
    result = summarize_source("http://test.com", "Too short.", "federated learning")
    assert result["summary"] == "Content too short or unavailable."
    print("✅ Short content handled gracefully")

if __name__ == "__main__":
    test_summarize_source()
    test_synthesize_research()
    test_short_content()
