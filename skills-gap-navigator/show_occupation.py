
import json
import webbrowser
from html import escape

from config import OUTPUT_DIR

data_file = OUTPUT_DIR / "occupation.json"

with data_file.open(encoding="utf-8") as file:
    profile = json.load(file)

datasets = profile["datasets"]
occupation = datasets["occupation_data"][0]

total_records = sum(len(records) for records in datasets.values())

sections = []

for name, records in sorted(datasets.items()):
    heading = name.replace("_", " ").capitalize()
    raw_json = escape(json.dumps(records, indent=4, ensure_ascii=False))

    sections.append(f"""
        <details>
            <summary>
                {escape(heading)}
                <span class="count">{len(records)} records</span>
            </summary>
            <pre>{raw_json}</pre>
        </details>
    """)

dataset_sections = "\n".join(sections)
complete_json = escape(json.dumps(profile, indent=4, ensure_ascii=False))

html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Skills Gap Navigator</title>
    <style>
        body {{
            font-family: Segoe UI, sans-serif;
            background: #f4f5f7;
            color: #202124;
            max-width: 1000px;
            margin: 40px auto;
            padding: 24px;
        }}

        article {{
            background: white;
            border-radius: 12px;
            padding: 32px;
            box-shadow: 0 4px 16px #00000010;
        }}

        p {{
            line-height: 1.6;
        }}

        .metadata {{
            display: flex;
            flex-wrap: wrap;
            gap: 24px;
            padding: 16px 0;
            color: #555;
        }}

        details {{
            border: 1px solid #ddd;
            border-radius: 8px;
            margin: 12px 0;
            overflow: hidden;
        }}

        summary {{
            cursor: pointer;
            padding: 16px;
            font-weight: 600;
        }}

        summary:hover {{
            background: #f4f5f7;
        }}

        .count {{
            float: right;
            font-weight: normal;
            font-size: 14px;
            color: #666;
        }}

        pre {{
            white-space: pre-wrap;
            overflow-wrap: anywhere;
            background: #f4f5f7;
            padding: 20px;
            margin: 0;
            font-size: 13px;
        }}

        footer {{
            font-size: 14px;
            color: #555;
        }}
    </style>
</head>
<body>
    <h1>Skills Gap Navigator</h1>

    <article>
        <h2>{escape(occupation["title"])}</h2>

        <p>{escape(occupation["description"])}</p>

        <div class="metadata">
            <span>O*NET-SOC: {escape(profile["onetsoc_code"])}</span>
            <span>Database: {escape(profile["onet_version"])}</span>
            <span>{len(datasets)} datasets</span>
            <span>{total_records:,} records</span>
        </div>

        <h2>Occupational data</h2>

        {dataset_sections}

        <h2>Complete source profile</h2>

        <details>
            <summary>View complete raw JSON</summary>
            <pre>{complete_json}</pre>
        </details>
    </article>

    <footer>
        <p>
            Source: O*NET {escape(profile["onet_version"])} Database,
            U.S. Department of Labor,
            Employment and Training Administration.
            <a href="https://creativecommons.org/licenses/by/4.0/">
                CC BY 4.0
            </a>.
        </p>
    </footer>
</body>
</html>
"""

output_file = OUTPUT_DIR / "occupation.html"
output_file.write_text(html, encoding="utf-8")

webbrowser.open(output_file.resolve().as_uri())
