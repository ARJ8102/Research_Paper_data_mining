# src/llm_agents/claude_agent.py

import os
import json
from typing import Dict, Any

from src.llm_agents.base_agent import BaseLLMAgent

try:
    import anthropic
except ImportError:
    anthropic = None


EXTRACTION_SYSTEM = (
    "You are an expert in electrospun nanofibers and PFAS adsorption. "
    "Extract structured experimental data into a JSON object with the same keys as the GPT agent."
)

SUMMARY_SYSTEM = (
    "You summarize PFAS + electrospun nanofiber papers. "
    "Return JSON with keys: summary_short, summary_detailed, key_findings_bullets."
)


class ClaudeAgent(BaseLLMAgent):
    name = "claude"

    def __init__(self):
        if anthropic is None:
            raise ImportError("anthropic package not installed. pip install anthropic")
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def _call_json(self, system_prompt: str, user_content: str) -> Dict[str, Any]:
        msg = self.client.messages.create(
            model="claude-3-5-sonnet-latest",
            system=system_prompt,
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": user_content
                            + "\n\nReturn ONLY a JSON object. No explanation.",
                        }
                    ],
                }
            ],
        )
        text = msg.content[0].text
        try:
            return json.loads(text)
        except Exception:
            return {}

    def extract_fields(self, text: str, meta: Dict | None = None) -> Dict:
        meta = meta or {}
        user = f"METADATA:\n{json.dumps(meta, ensure_ascii=False)}\n\nPAPER TEXT:\n{text[:6000]}"
        data = self._call_json(EXTRACTION_SYSTEM, user)
        for k in ["paper_id", "title", "doi", "year", "journal"]:
            if k not in data or data[k] is None:
                if k in meta:
                    data[k] = meta[k]
        return data

    def summarize(self, text: str, meta: Dict | None = None) -> Dict:
        meta = meta or {}
        header = {
            "paper_id": meta.get("paper_id"),
            "title": meta.get("title"),
            "doi": meta.get("doi"),
        }
        user = f"METADATA:\n{json.dumps(header, ensure_ascii=False)}\n\nPAPER TEXT:\n{text[:12000]}"
        return self._call_json(SUMMARY_SYSTEM, user)
