serve:
    python3 -m http.server

# Build Tailwind CSS into site/css/tailwind.css
css:
    npx @tailwindcss/cli -i styles/tailwind.css -o site/css/tailwind.css --minify

# Rebuild Tailwind CSS on change
css-watch:
    npx @tailwindcss/cli -i styles/tailwind.css -o site/css/tailwind.css --watch

# Convert events.yml into site/socials/events.json
events:
    uv run build_events.py

deploy: events css
    npx gh-pages -d site
