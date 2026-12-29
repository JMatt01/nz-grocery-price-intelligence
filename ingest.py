import json
import sys
from pathlib import Path

import requests

day = sys.argv[1]  # e.g. 2026-12-26

response = requests.get("http://127.0.0.1:8000/sales",
                        params={"day": day}, timeout=10)
response.raise_for_status()  # stop if the API returned an error
rows = response.json()

folder = Path("data/raw")
folder.mkdir(parents=True, exist_ok=True)
(folder / f"sales_{day}.json").write_text(json.dumps(rows, indent=2))

print(f"Saved {len(rows)} sales for {day}")