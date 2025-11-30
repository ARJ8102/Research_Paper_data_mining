# src/llm_agents/llama_local_agent.py

import json
from typing import Dict, Any, Optional

import requests

from src.llm_agents.base_agent import BaseLLMAgent

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"


EXTRACTION_SYSTEM = """
You are an expert in electrospun nanofibers and PFAS adsorption.

Your task is to extract structured experimental data from the given paper text.

You MUST return STRICTLY valid JSON with this structure:

{
  "values": {
    "polymer": string or null,
    "inorganic_materials": string or null,
    "surface_modification": string or null,

    "fiber_diameter_nm": number or null,
    "porosity_percent": number or null,
    "fiber_thickness_um": number or null,
    "surface_area_m2_g": number or null,

    "voltage_kV": number or null,
    "flow_rate_mL_h": number or null,
    "collector_distance_cm": number or null,
    "spinning_time_h": number or null,

    "pfas_type": string or null,
    "initial_concentration_ppb": number or null,
    "pH": number or null,
    "temperature_C": number or null,
    "adsorption_capacity_mg_g": number or null
  },
  "confidences": {
    "<same keys as above>": number between 0 and 1
  }
}

Rules:
- If a value is not explicitly reported in the text, set the value to null and confidence to 0.0.
- If you infer a value approximately, set a medium confidence (e.g., 0.4–0.6).
- If you clearly see a numeric value or parameter, set confidence >= 0.8.
- DO NOT include any keys other than 'values' and 'confidences'.
- DO NOT include explanations, comments, or extra text. Only output the JSON.
"""

SUMMARY_SYSTEM = """
You summarize PFAS + electrospun nanofiber papers for a researcher.

Return STRICTLY valid JSON with:
{
  "summary_short": "3-6 sentences...",
  "summary_detailed": "1-3 paragraphs...",
  "key_findings_bullets": ["bullet1", "bullet2", "..."]
}

Focus on:
- materials used (polymer, surface modification)
- key process parameters (voltage, diameter, etc. if available)
- PFAS type and removal performance
- any notable trends or conclusions

DO NOT include any keys other than the three above.
DO NOT include explanations, markdown, or comments. Only JSON.
"""


class LlamaLocalAgent(BaseLLMAgent):
    name = "llama_local"

    def __init__(self, url: str = OLLAMA_URL, model: str = MODEL_NAME):
        self.url = url
        self.model = model

    def _call_ollama(self, prompt: str) -> Optional[str]:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
        }
        try:
            resp = requests.post(self.url, json=payload, timeout=300)
            resp.raise_for_status()
            data = resp.json()
            # Ollama returns {"response": "...", "done": true, ...}
            return data.get("response", "")
        except Exception as e:
            print(f"[LLaMA] Error calling Ollama: {e}")
            return None

    def _call_json(self, system: str, user: str) -> Dict[str, Any]:
        full_prompt = system.strip() + "\n\nPAPER:\n" + user.strip()
        text = self._call_ollama(full_prompt)
        if not text:
            return {}
        # Try to locate JSON in the response (LLaMA might wrap it in text)
        text = text.strip()
        # crude but practical: find first '{' and last '}'
        try:
            start = text.index("{")
            end = text.rindex("}") + 1
            json_str = text[start:end]
            return json.loads(json_str)
        except Exception as e:
            print(f"[LLaMA] Failed to parse JSON: {e}\nResponse was:\n{text[:500]}")
            return {}

    def extract_fields(self, text: str, meta: Dict | None = None) -> Dict[str, Any]:
        meta = meta or {}
        user = text[:12000]  # avoid insanely long prompts
        data = self._call_json(EXTRACTION_SYSTEM, user)

        # Ensure both subdicts exist
        values = data.get("values", {}) if isinstance(data, dict) else {}
        confidences = data.get("confidences", {}) if isinstance(data, dict) else {}

        # Attach IDs / metadata directly into values
        for key in ["paper_id", "title", "doi", "year", "journal"]:
            if key not in values or values.get(key) in (None, ""):
                if key in meta:
                    values[key] = meta[key]

        return {
            "values": values,
            "confidences": confidences,
        }

    def summarize(self, text: str, meta: Dict | None = None) -> Dict[str, Any]:
        meta = meta or {}
        header = {
            "paper_id": meta.get("paper_id"),
            "title": meta.get("title"),
            "doi": meta.get("doi"),
        }
        user = json.dumps(header, ensure_ascii=False) + "\n\n" + text[:12000]
        data = self._call_json(SUMMARY_SYSTEM, user)

        return data
