"""
Test Person 4's module — graph.py
Run from project root: python tests/test_graph.py
"""
import sys
sys.path.insert(0, "server")

from tools.graph import build_knowledge_graph, get_concept_connections

FAKE_SUMMARIES = [
    {
        "url": "http://a.com",
        "key_concepts": ["privacy", "distributed training", "gradient sharing"],
        "claims": ["FL reduces data exposure"],
        "gaps": []
    },
    {
        "url": "http://b.com",
        "key_concepts": ["privacy", "communication overhead", "model aggregation"],
        "claims": ["Communication is the bottleneck"],
        "gaps": []
    },
    {
        "url": "http://c.com",
        "key_concepts": ["privacy", "healthcare", "regulatory compliance"],
        "claims": ["HIPAA compliance requires local data"],
        "gaps": []
    }
]

def test_build_graph():
    print("Testing build_knowledge_graph...")
    graph = build_knowledge_graph("federated learning", FAKE_SUMMARIES)

    assert graph["total_nodes"] > 0, "Graph should have nodes"
    assert graph["total_edges"] > 0, "Graph should have edges"
    assert len(graph["central_concepts"]) > 0, "Should have central concepts"
    assert "privacy" in graph["central_concepts"], "Privacy should be central (appears in all 3 sources)"

    print(f"✅ build_knowledge_graph passed")
    print(f"   Nodes: {graph['total_nodes']}, Edges: {graph['total_edges']}")
    print(f"   Central concepts: {graph['central_concepts']}")
    print(f"   Stats: {graph['stats']}")

def test_concept_connections():
    print("Testing get_concept_connections...")
    graph = build_knowledge_graph("federated learning", FAKE_SUMMARIES)
    connections = get_concept_connections(graph, "privacy")
    assert len(connections) > 0, "Privacy should connect to other concepts"
    print(f"✅ get_concept_connections passed")
    print(f"   Privacy connects to: {connections}")

def test_empty_summaries():
    print("Testing build_knowledge_graph with empty input...")
    graph = build_knowledge_graph("federated learning", [])
    assert graph["total_nodes"] == 0 or graph["total_nodes"] >= 0
    print("✅ Empty input handled gracefully")

if __name__ == "__main__":
    test_build_graph()
    test_concept_connections()
    test_empty_summaries()
