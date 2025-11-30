# src/pipeline/schema.py

from typing import Optional, List
from pydantic import BaseModel, Field


class PaperRecord(BaseModel):
    # ---------------- BASIC INFO ----------------
    paper_id: str = Field(..., description="Unique ID: DOI or filename stem")
    title: Optional[str] = None
    doi: Optional[str] = None
    year: Optional[int] = None
    journal: Optional[str] = None

    # ---------------- MATERIAL PROPERTIES ----------------
    polymer: Optional[str] = None
    inorganic_materials: Optional[str] = None
    surface_modification: Optional[str] = None

    # ---------------- NANOFIBER GEOMETRY ----------------
    fiber_diameter_nm: Optional[float] = None
    porosity_percent: Optional[float] = None
    fiber_thickness_um: Optional[float] = None
    surface_area_m2_g: Optional[float] = None

    # ---------------- SPINNING PARAMETERS ----------------
    voltage_kV: Optional[float] = None
    flow_rate_mL_h: Optional[float] = None
    collector_distance_cm: Optional[float] = None
    spinning_time_h: Optional[float] = None

    # ---------------- EXPERIMENTAL & PFAS ----------------
    pfas_type: Optional[str] = None
    initial_concentration_ppb: Optional[float] = None
    pH: Optional[float] = None
    temperature_C: Optional[float] = None
    adsorption_capacity_mg_g: Optional[float] = None

    # ---------------- SUMMARIES ----------------
    summary_short: Optional[str] = None
    summary_detailed: Optional[str] = None
    key_findings_bullets: Optional[List[str]] = None

    # ---------------- QUALITY / DIAGNOSTICS ----------------
    missing_fields: Optional[List[str]] = None
    low_conf_fields: Optional[List[str]] = None
