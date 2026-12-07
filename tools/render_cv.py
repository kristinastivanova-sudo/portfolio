#!/usr/bin/env python3
"""Render a CV page in src/cv/ to an A4 PDF with real, selectable text.

    python3 tools/render_cv.py src/cv/cv-product.html assets/p/Kristina_Gaytandzhieva_CV_2026.pdf

Needs Playwright with Chromium (pip install playwright && playwright install chromium).
Fonts load from Google Fonts, so it needs the internet.
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

src, out = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2])
out.parent.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(src.as_uri(), wait_until='networkidle')
    pg.evaluate('document.fonts.ready')
    pg.pdf(path=str(out), format='A4', print_background=True, prefer_css_page_size=True)
    b.close()
print('wrote', out)
