serve:
    python3 -m http.server

# Convert events.yml into site/socials/events.json
events:
    uv run build_events.py

deploy: events
    npx gh-pages -d site
