
import json

from config import DATA_DIR, ONET_VERSION, OUTPUT_DIR

OCCUPATION_CODE = "39-4031.00"

profile = {
    "onet_version": ONET_VERSION,
    "onetsoc_code": OCCUPATION_CODE,
    "datasets": {},
}

for data_file in sorted(DATA_DIR.rglob("*.json")):
    with data_file.open(encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        continue

    rows = data.get("row", [])

    matches = [
        row for row in rows
        if isinstance(row, dict)
        and row.get("onetsoc_code") == OCCUPATION_CODE
    ]

    if matches:
        profile["datasets"][data_file.stem] = matches
        print(f"{data_file.stem}: {len(matches)} records")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_file = OUTPUT_DIR / "occupation.json"

output_file.write_text(
    json.dumps(profile, indent=4, ensure_ascii=False),
    encoding="utf-8",
)

print(f"\nDatasets collected: {len(profile['datasets'])}")
print(f"Saved to: {output_file}")
