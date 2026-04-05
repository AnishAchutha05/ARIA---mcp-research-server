import json
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types

from tools.search import search_web
from tools.scraper import scrape_url
from tools.summarizer import summarize_source, synthesize_research
from tools.graph import build_knowledge_graph

app = Server("aria-research")

@app.list_tools()
async def list_tools():
    return [
        types.Tool(
            name="research_topic",
            description="Fully research a topic: search web, scrape sources, summarize, build knowledge graph, and return a complete research brief.",
            inputSchema={
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "description": "The topic to research"},
                    "max_sources": {"type": "integer", "description": "Max sources to analyze (default 5)", "default": 5}
                },
                "required": ["topic"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name != "research_topic":
        raise ValueError(f"Unknown tool: {name}")

    topic = arguments["topic"]
    max_sources = arguments.get("max_sources", 5)

    print(f"[ARIA] Searching for: {topic}")
    search_results = search_web(topic, max_results=max_sources)

    summaries = []
    for result in search_results:
        print(f"[ARIA] Scraping: {result['url']}")
        scraped = scrape_url(result["url"])

        if scraped["success"]:
            print(f"[ARIA] Summarizing: {result['url']}")
            summary = summarize_source(result["url"], scraped["content"], topic)
            summaries.append(summary)

    print(f"[ARIA] Building knowledge graph...")
    graph = build_knowledge_graph(topic, summaries)

    print(f"[ARIA] Synthesizing research brief...")
    brief = synthesize_research(topic, summaries)

    output = {
        "topic": topic,
        "sources_analyzed": len(summaries),
        "central_concepts": graph["central_concepts"],
        "knowledge_graph": {
            "nodes": graph["total_nodes"],
            "edges": graph["total_edges"]
        },
        "research_brief": brief,
        "graph_data": graph
    }

    import os
    os.makedirs("output", exist_ok=True)
    with open(f"output/{topic.replace(' ', '_')}_research.json", "w") as f:
        json.dump(output, f, indent=2)

    return [types.TextContent(type="text", text=json.dumps(output, indent=2))]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
