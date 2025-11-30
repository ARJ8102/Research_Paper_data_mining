# src/pipeline/extractor.py
from pathlib import Path
import json, streamlit as st
from src.ingest.pdf_loader import load_pdf_text
from src.llm_agents.gpt_agent import GPTAgent
from src.pipeline.writer import write_csv

def extract_fields_safe(agent, text, pid, fields):
    """Runs LLM + ensures valid JSON output."""
    try:
        result = agent.extract_fields(text, pid, fields)

        # If string → try parse JSON
        if isinstance(result, str):
            result = json.loads(result)

        # Force missing fields = empty
        for f in fields:
            if f not in result: 
                result[f] = None

        result["id"] = pid
        return result

    except Exception as e:
        st.error(f"⚠ Extraction failed for {pid}: {e}")
        return {"id": pid, **{f: None for f in fields}}  # still returns row


def run_extraction_batch(pdf_dir):
    pdf_dir = Path(pdf_dir)
    files = list(pdf_dir.glob("*.pdf"))

    if len(files) == 0:
        st.error("🚫 No PDFs found.")
        return []

    results = []
    prog = st.progress(0.0)

    agent = GPTAgent()  # one instance → saves $$

    for i, pdf in enumerate(files, start=1):
        st.write(f"🔍 Extracting: **{pdf.name}**")
        text = load_pdf_text(str(pdf))
        fields = st.session_state.get("extract_fields", [])
        result = extract_fields_safe(agent, text, pdf.stem, fields)

        results.append(result)
        prog.progress(i/len(files))

    write_csv(results)
    st.success("✅ Extraction Complete — CSV saved in `data/outputs/`")
    return results
