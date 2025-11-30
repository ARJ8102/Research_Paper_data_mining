# src/llm_agents/gemini_agent.py

import os
import json
from typing import Dict, Any

from src.llm_agents.base_agent import BaseLLMAgent

try:
    import google.generativeai as genai
except ImportError:
    genai = None


SYSTEM_EXTRACTION = """
You extract structured experimental data about electrospun nanofibers and PFAS.
Return ONLY a JSON object with the same keys as the GPT agent.
"""

SYSTEM_SUMMARY = """
You summarize PFAS + nanofiber adsorption papers.
Return JSON with summary_short, summary_detailed, key_findings_bullets.
"""


class GeminiAgent(BaseLLMAgent):
    name = "gemini"

    def __init__(self):
        if genai is None:
            raise ImportError("google-generativeai package not installed. pip install google-generativeai")
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not set in environment")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-1.5-pro")

    def _call_json(self, system_prompt: str, user_content: str) -> Dict[str, Any]:
        prompt = system_prompt + "\n\n" + user_content + "\n\nReturn ONLY a JSON object."
        resp = self.model.generate_content(prompt)
        text = resp.text
        try:
            return json.loads(text)
        except Exception:
            return {}

    def extract_fields(self, text: str, meta: Dict | None = None) -> Dict:
        meta = meta or {}
        user = f"METADATA:\n{json.dumps(meta, ensure_ascii=False)}\n\nPAPER TEXT:\n{text[:6000]}"
        data = self._call_json(SYSTEM_EXTRACTION, user)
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
        return self._call_json(SYSTEM_SUMMARY, user)
