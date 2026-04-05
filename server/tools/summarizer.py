import os
import json
import anthropic
from dotenv import load_dotenv

load_dotenv()
ai = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def summarize_source(url: str, content: str, topic: str) -> dict:
    """
    Use Claude to extract structured insights from a single source.
    Returns {url, summary, key_concepts, claims, gaps}.
    """
    if not content or len(content) < 100:
        return {
            "url": url,
            "summary": "Content too short or unavailable.",
            "key_concepts": [],
            "claims": [],
            "gaps": []
        }

    prompt = f"""You are a research analyst. Analyze the following text about "{topic}" and respond ONLY with valid JSON (no markdown, no extra text).

Text:
{content[:4000]}

Respond with this exact JSON structure:
{{
  "summary": "2-3 sentence summary of what this source says",
  "key_concepts": ["concept1", "concept2", "concept3"],
  "claims": ["main claim or finding 1", "main claim or finding 2"],
  "gaps": ["limitation or gap mentioned 1"]
}}"""

    response = ai.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=800,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()

    try:
        parsed = json.loads(raw)
        parsed["url"] = url
        return parsed
    except json.JSONDecodeError:
        return {
            "url": url,
            "summary": raw[:300],
            "key_concepts": [],
            "claims": [],
            "gaps": []
        }


def synthesize_research(topic: str, source_summaries: list[dict]) -> str:
    """
    Take all source summaries and generate a final research brief.
    Returns a formatted markdown string.
    """
    summaries_text = ""
    for i, s in enumerate(source_summaries, 1):
        summaries_text += f"\nSource {i} ({s.get('url', 'unknown')}):\n"
        summaries_text += f"Summary: {s.get('summary', '')}\n"
        summaries_text += f"Key Concepts: {', '.join(s.get('key_concepts', []))}\n"
        summaries_text += f"Claims: {'; '.join(s.get('claims', []))}\n"

    prompt = f"""You are a senior research scientist. Based on these source analyses about "{topic}", write a comprehensive research brief.

{summaries_text}

Write a structured research brief with these sections:
1. Executive Summary (3-4 sentences)
2. Key Themes (bullet points)
3. Consensus Findings (what sources agree on)
4. Contradictions or Debates (where sources disagree)
5. Research Gaps & Future Directions
6. Recommended Next Steps for a researcher

Be specific, cite source numbers where relevant. Use markdown formatting."""

    response = ai.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text
