import os, json, re
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def build_prompt(fields, paper_id):
    field_lines = "\n".join([f'- "{f}"' for f in fields])

    return f"""
You are a PFAS research extraction model. You extract **only requested information** from academic PDF text.

RULES:
• Output ONLY VALID JSON — no commentary, no markdown
• If a field is missing → use null
• Convert values to numbers when possible
• Convert units automatically:
   - μm → nm  (1 μm = 1000 nm)
   - ppb → μg/L (1:1)
• If multiple values exist → return list [ ]

Extract fields:

{field_lines}

Return using EXACT format ↓↓↓

{{
  "id": "{paper_id}",
  "fields": {{
    <field_name>: <value or null>
  }}
}}
"""


def safe_json(response):
    """Fix minor JSON formatting errors automatically."""
    try:
        return json.loads(response)
    except:
        # remove trailing text or markdown fences
        cleaned = re.sub(r"```json|```|`", "", response).strip()
        try:
            return json.loads(cleaned)
        except:
            return {"error": "JSON Parse Failed", "raw": response}


class GPTAgent:
    def extract_fields(self, text, paper_id, fields):
        prompt = build_prompt(fields, paper_id)

        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": text[:10000]}   # chunk limited to reduce cost
            ]
        )

        return safe_json(resp.choices[0].message.content)
