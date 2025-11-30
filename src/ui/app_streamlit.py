from dotenv import load_dotenv
load_dotenv()
# ========== FORCE PYTHON TO SEE PROJECT ROOT ==========
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
# ======================================================

import streamlit as st
from src.pipeline.extractor import run_extraction_batch


st.set_page_config(page_title="PFAS Extractor", layout="wide")

st.title("📄 PFAS Research Extractor — LLM Powered")
st.subheader("Select fields → Upload PDFs → Extract → Auto CSV")

# ========= USER SELECTS EXTRACTION FIELDS ========= #

fields_available = {
    "fiber_diameter_nm": "Fiber Diameter (nm)",
    "porosity_percent": "Porosity (%)",
    "fiber_thickness_um": "Fiber Thickness (µm)",
    "surface_area_m2_g": "Surface Area (m²/g)",
    "polymer": "Polymer Type",
    "inorganic_materials": "Inorganic Additives",
    "polymer_molecular_weight": "Polymer Mw",
    "surface_modification": "Surface Modification",
    "voltage_kV": "Voltage (kV)",
    "flow_rate_mL_h": "Flow Rate (mL/h)",
    "collector_distance_cm": "Collector Distance (cm)",
    "spinning_time_h": "Spinning Time (h)",
    "pfas_type": "PFAS Type",
    "initial_concentration_ppb": "Initial Conc (ppb)",
    "pH": "pH",
    "temperature_C": "Temperature (°C)",
    "contact_time_h": "Contact Time (h)",
    "pfas_removal_percent": "Removal Efficiency (%)",
    "adsorption_capacity_mg_g": "Adsorption Capacity (mg/g)"
}

selected = st.multiselect("🧪 Choose Extraction Fields", fields_available.keys())
st.session_state["extract_fields"] = selected


# ========= PDF UPLOAD ========= #

uploads = st.file_uploader("Upload PDFs", type=["pdf"], accept_multiple_files=True)

if uploads:
    import os
    os.makedirs(".tmp_extract/pdfs", exist_ok=True)

    for file in uploads:
        with open(f".tmp_extract/pdfs/{file.name}", "wb") as f:
            f.write(file.read())

    st.success(f"{len(uploads)} PDFs uploaded successfully.")


# ========= RUN EXTRACTION ========= #

if st.button("🚀 EXTRACT & GENERATE CSV"):
    if len(selected) == 0:
        st.error("Select at least *one* field to extract!")
    else:
        results = run_extraction_batch(".tmp_extract/pdfs")
        st.success("Extraction complete. CSV saved in data/outputs/")
        st.write(results)
