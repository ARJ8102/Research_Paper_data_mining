# src/pipeline/validator.py

from typing import Dict, Any, Optional


def _to_float(value: Any) -> Optional[float]:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def validate_record_dict(d: Dict[str, Any]) -> Dict[str, Any]:
    """
    Fix obvious type issues: cast numerics, clean strings, etc.
    Very lightweight; extend as needed.
    """
    numeric_fields = [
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

    for field in numeric_fields:
        if field in d:
            d[field] = _to_float(d.get(field))

    # Trim strings
    for field, val in list(d.items()):
        if isinstance(val, str):
            d[field] = val.strip()

    return d
