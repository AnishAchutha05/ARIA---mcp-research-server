"""
ARIA CLI Client
Run this to interact with the ARIA MCP server from the terminal.

Usage:
    python aria_client.py "federated learning in healthcare"
    python aria_client.py "transformer architecture" 3
"""
import sys
import json
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def run_research(topic: str, max_sources: int = 5):
    server_params = StdioServerParameters(
        command="python",
        args=["../server/main.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            print(f"\n🔍 ARIA is researching: {topic}\n")
            print("=" * 60)

            result = await session.call_tool(
                "research_topic",
                {"topic": topic, "max_sources": max_sources}
            )

            data = json.loads(result.content[0].text)

            print(f"\n✅ Sources analyzed: {data['sources_analyzed']}")
            print(f"🧠 Central concepts: {', '.join(data['central_concepts'][:5])}")
            print(f"🗺️  Knowledge graph: {data['knowledge_graph']['nodes']} nodes, {data['knowledge_graph']['edges']} edges")
            print("\n" + "=" * 60)
            print("\n📄 RESEARCH BRIEF:\n")
            print(data["research_brief"])
            print("\n" + "=" * 60)
            print(f"\n💾 Full output saved to: output/{topic.replace(' ', '_')}_research.json")

if __name__ == "__main__":
    topic = " ".join(sys.argv[1:-1]) if len(sys.argv) > 2 else " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "federated learning"
    sources = int(sys.argv[-1]) if len(sys.argv) > 2 and sys.argv[-1].isdigit() else 5
    asyncio.run(run_research(topic, sources))
