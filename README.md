# rocketsalad.net

One-page teaser for Impassable, the off-road 4x4 game by the studio Rocket Salad. Live at https://rocketsalad.net/impassable; the root 302-redirects there until the studio gets its own home page.

## Layout

- `src/index.template.html` — the whole page (HTML, CSS, JS). Scenery is drawn in JS; vehicles, props and icons are inlined at build time.
- `gen_assets.py` — generates every SVG in `assets/` (vehicles, props, icons). Edit the script, not the SVGs. `assets/vehicle-fallback.svg` is the one hand-written file.
- `build.py` — inlines `assets/*.svg` into the template and writes `dist/index.html`.
- `src/og.png` — social share image (`node notes/og.cjs` re-renders it from a local server on port 8791).
- `worker/index.js` — Cloudflare Worker `rocketsalad-website`; serves the R2 bucket of the same name, redirects `www` to the apex and `/` to `/impassable`. Deployed through the Cloudflare API (script upload), not by `publish.sh`.
- `notes/` — copy options and the QA scripts (`qa.cjs` screenshots, `contrast.py` text contrast, `ascii.py` rough layout dump).

## Build and publish

```sh
python3 gen_assets.py && python3 build.py   # writes dist/index.html
bash publish.sh                             # rebuilds and syncs dist/ to R2 (needs the aws "r2" profile)
```

Preview locally with `python3 -m http.server 8791 --directory dist`.

The Worker only needs redeploying when `worker/index.js` changes; `publish.sh` does not do that.
