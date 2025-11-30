# src/ingest/pdf_loader.py

import fitz  # Correct: from PyMuPDF

def load_pdf_text(pdf_path: str) -> str:
    try:
        doc = fitz.open(pdf_path)  # WORKS only with PyMuPDF
        text = "\n".join(page.get_text("text") for page in doc)
        return text
    except Exception as e:
        raise RuntimeError(f"❌ Failed to read PDF {pdf_path}: {e}")
