import fitz  # PyMuPDF

def load_pdf_text(path):
    try:
        doc = fitz.open(path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        return f"ERROR_READING_PDF: {e}"
