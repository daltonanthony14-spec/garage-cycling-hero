#!/usr/bin/env python3
"""Build the standalone app (index.html) from src/src.html.

Steps: put the Raging River trail data in, inline three.js r158 so the page
works offline, and wrap it in a full HTML page with the home-screen manifest.

Run from the repo root:  python3 tools/build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CDN_TAG = '<script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>'

src = (ROOT / "src/src.html").read_text(encoding="utf-8")
trail = (ROOT / "data/raging-river/trail.json").read_text(encoding="utf-8").strip()
three = (ROOT / "vendor/three.min.js").read_text(encoding="utf-8")

assert "__TRAIL_DATA__" in src, "trail placeholder missing from src.html"
assert CDN_TAG in src, "three.js script tag missing from src.html"

body = src.replace("__TRAIL_DATA__", trail, 1)
body = body.replace(CDN_TAG, "<script>/* three.js r158, MIT license */\n" + three + "</script>", 1)
body = body.replace("<title>Fernwater Loop</title>", "", 1)

head = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    "<title>Garage Cycling Hero</title>"
    '<link rel="manifest" href="manifest.webmanifest">'
    '<meta name="theme-color" content="#0b0f0e">'
    '<meta name="mobile-web-app-capable" content="yes">'
    '<link rel="icon" href="icons/icon-192.png">'
    "</head><body>\n"
)
out = head + body + "\n</body></html>\n"
(ROOT / "index.html").write_text(out, encoding="utf-8")
print(f"wrote index.html ({len(out)/1e6:.2f} MB)")
