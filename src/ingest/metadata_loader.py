# metadata_loader.py
# src/ingest/metadata_loader.py

import pandas as pd

def load_metadata(csv_file_path: str):
    """
    Loads metadata.csv → returns dict keyed by DOI or filename stem.
    Columns expected (flexible):
        doi, title, year, journal
    """

    df = pd.read_csv(csv_file_path)

    meta = {}

    for _, row in df.iterrows():
        key = str(row.get("doi", "")).strip() or None
        if not key:                       # fallback if no DOI available
            key = str(row.get("filename", "")).replace(".pdf", "")

        meta[key] = {
            "doi": row.get("doi"),
            "title": row.get("title"),
            "year": row.get("year"),
            "journal": row.get("journal"),
        }

    return meta
