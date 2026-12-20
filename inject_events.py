# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Copy the events from events.yml into site/socials/index.html as JSON.

The JSON goes inside the <script id="regional-events" type="application/json">
element, replacing whatever was there before, so it is safe to run repeatedly.

Usage: uv run inject_events.py
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).parent
EVENTS_FILE = ROOT / "events.yml"
PAGE_FILE = ROOT / "site" / "socials" / "index.html"

PATTERN = re.compile(
    r'(<script id="regional-events" type="application/json">)(.*?)(</script>)',
    re.DOTALL,
)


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
    page = PAGE_FILE.read_text()

    if not PATTERN.search(page):
        sys.exit(f'No <script id="regional-events"> element found in {PAGE_FILE}')

    # Escape "</" so event text can never close the script element early
    data = json.dumps(events, indent=2, ensure_ascii=False).replace("</", "<\\/")
    page = PATTERN.sub(lambda m: f"{m[1]}\n{data}\n  {m[3]}", page, count=1)

    PAGE_FILE.write_text(page)
    print(f"Wrote {len(events)} events into {PAGE_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
