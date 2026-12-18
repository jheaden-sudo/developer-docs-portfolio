import json

from config import DATA_DIR

data_file = DATA_DIR / "occupation_data.json"

with data_file.open(encoding="utf-8") as file:
    data = json.load(file)

for occupation in data["row"]:
    if occupation["onetsoc_code"] == "39-4031.00":
        print(json.dumps(occupation, indent=4))
        break
