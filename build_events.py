# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Convert events.yml into site/socials/events.json for the socials page to load.

Usage: uv run build_events.py
"""

import json
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).parent
EVENTS_FILE = ROOT / "events.yml"
JSON_FILE = ROOT / "site" / "socials" / "events.json"


def load_events() -> list[dict]:
    events = yaml.safe_load(EVENTS_FILE.read_text())["events"]
    for event in events:
        # Fail early on typos in dates rather than on the page
        for key in ("date", "end_date"):
            if key in event:
                date.fromisoformat(str(event[key]))
                event[key] = str(event[key])
    return sorted(events, key=lambda event: event["date"])


def main() -> None:
    events = load_events()
    JSON_FILE.write_text(json.dumps(events, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {len(events)} events to {JSON_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
