#!/usr/bin/env bash
# Build and publish rocketsalad.net (R2 bucket rocketsalad-website, served by Worker rocketsalad-website).
set -euo pipefail
cd "$(dirname "$0")"
python3 gen_assets.py >/dev/null
python3 build.py
rm -f dist/sheet.html
cp src/og.png dist/og.png
printf 'User-agent: *\nAllow: /\nSitemap: https://rocketsalad.net/sitemap.xml\n' > dist/robots.txt
printf '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>https://rocketsalad.net/impassable</loc></url>\n</urlset>\n' > dist/sitemap.xml
aws --profile r2 --endpoint-url https://3212719d3a5c3c91178ad2a720a15032.r2.cloudflarestorage.com \
  s3 sync dist/ s3://rocketsalad-website/ --delete --exclude .DS_Store
