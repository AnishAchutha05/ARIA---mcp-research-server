import networkx as nx

def build_knowledge_graph(topic: str, source_summaries: list[dict]) -> dict:
    """
    Build a knowledge graph from extracted concepts across sources.
    Returns {nodes, edges, central_concepts, stats}.
    """
    G = nx.Graph()
    concept_sources = {}

    for i, source in enumerate(source_summaries):
        concepts = source.get("key_concepts", [])
        normalized = [c.lower().strip() for c in concepts if c.strip()]

        topic_node = topic.lower().strip()
        if topic_node not in G:
            G.add_node(topic_node, type="topic", weight=10)

        for concept in normalized:
            if not concept:
                continue

            if concept not in G:
                G.add_node(concept, type="concept", weight=1)
            else:
                G.nodes[concept]["weight"] = G.nodes[concept].get("weight", 1) + 1

            if concept not in concept_sources:
                concept_sources[concept] = []
            concept_sources[concept].append(i)

            if not G.has_edge(topic_node, concept):
                G.add_edge(topic_node, concept, weight=1)
            else:
                G[topic_node][concept]["weight"] += 1

            for other_concept in normalized:
                if other_concept != concept and not G.has_edge(concept, other_concept):
                    G.add_edge(concept, other_concept, weight=1, relation="co-occurs")

    if len(G.nodes) > 1:
        centrality = nx.degree_centrality(G)
        pagerank = nx.pagerank(G, weight="weight")
    else:
        centrality = {n: 1.0 for n in G.nodes}
        pagerank = {n: 1.0 for n in G.nodes}

    top_concepts = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:10]

    nodes_out = []
    for node in G.nodes:
        nodes_out.append({
            "id": node,
            "type": G.nodes[node].get("type", "concept"),
            "weight": G.nodes[node].get("weight", 1),
            "centrality": round(centrality.get(node, 0), 4),
            "pagerank": round(pagerank.get(node, 0), 4),
            "sources": concept_sources.get(node, [])
        })

    edges_out = []
    for u, v, data in G.edges(data=True):
        edges_out.append({
            "source": u,
            "target": v,
            "weight": data.get("weight", 1),
            "relation": data.get("relation", "related")
        })

    return {
        "topic": topic,
        "total_nodes": len(nodes_out),
        "total_edges": len(edges_out),
        "central_concepts": [c[0] for c in top_concepts],
        "nodes": nodes_out,
        "edges": edges_out,
        "stats": {
            "sources_analyzed": len(source_summaries),
            "unique_concepts": len([n for n in nodes_out if n["type"] == "concept"]),
            "avg_concepts_per_source": round(
                sum(len(s.get("key_concepts", [])) for s in source_summaries) / max(len(source_summaries), 1), 2
            )
        }
    }


def get_concept_connections(graph_data: dict, concept: str) -> list[str]:
    """
    Given a graph output, return all concepts connected to a given concept.
    """
    concept = concept.lower().strip()
    connected = []
    for edge in graph_data["edges"]:
        if edge["source"] == concept:
            connected.append(edge["target"])
        elif edge["target"] == concept:
            connected.append(edge["source"])
    return connected
