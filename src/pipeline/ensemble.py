# src/pipeline/ensemble.py

from typing import Dict, List, Any
from statistics import median


NUMERIC_KEYS = [
    "fiber_diameter_nm",
    "porosity_percent",
    "fiber_thickness_um",
    "surface_area_m2_g",
    "voltage_kV",
    "flow_rate_mL_h",
    "collector_distance_cm",
    "spinning_time_h",
    "initial_concentration_ppb",
    "pH",
    "temperature_C",
    "adsorption_capacity_mg_g",
]

TEXT_KEYS = [
    "polymer",
    "inorganic_materials",
    "surface_modification",
    "pfas_type",
]


def _ensemble_numeric(values: List[Any]) -> float | None:
    nums = [float(v) for v in values if v is not None]
    if not nums:
        return None
    return float(median(nums))


def _ensemble_text(values: List[Any]) -> str | None:
    vals = [str(v).strip() for v in values if v]
    if not vals:
        return None
    # simple majority vote
    return max(set(vals), key=vals.count)


def merge_agent_outputs(agent_outputs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    agent_outputs: list of dicts from each LLM agent, each already JSON.
    Returns a merged dict.
    """
    if not agent_outputs:
        return {}

    merged: Dict[str, Any] = {}

    # Basic meta from the first agent
    for key in ["paper_id", "title", "doi", "year", "journal"]:
        for out in agent_outputs:
            if key in out and out[key]:
                merged[key] = out[key]
                break

    # Numeric fields
    for key in NUMERIC_KEYS:
        merged[key] = _ensemble_numeric([o.get(key) for o in agent_outputs])

    # Text fields
    for key in TEXT_KEYS:
        merged[key] = _ensemble_text([o.get(key) for o in agent_outputs])

    # Summaries → take from first available agent (usually GPT/Claude)
    base = agent_outputs[0]
    merged["summary_short"] = base.get("summary_short")
    merged["summary_detailed"] = base.get("summary_detailed")
    merged["key_findings_bullets"] = base.get("key_findings_bullets")

    return merged
