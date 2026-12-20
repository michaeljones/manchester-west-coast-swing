serve:
    python3 -m http.server

# Copy events.yml into the socials page
events:
    uv run inject_events.py

deploy: events
    npx gh-pages -d site
