import csv
from pathlib import Path

OUTPUT = Path("data/outputs/extracted_data.csv")


def write_csv(records):
    # Flatten nested dict {"fields":{...}} → row with columns
    flat_rows = []

    for r in records:
        base = {"id": r.get("id")}
        fields = r.get("fields", {})

        # flatten 1 level only
        for k, v in fields.items():
            base[k] = v
        
        flat_rows.append(base)

    # ---- Write CSV ----
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    headers = sorted(set().union(*(row.keys() for row in flat_rows)))

    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(flat_rows)

    return OUTPUT
