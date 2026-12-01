#!/usr/bin/env python3
"""Write sitemap.xml for kuro.yoso.one, with every photograph in assets/works.js
listed as an image of the home page, so search engines can find them all
(the page itself only loads photographs as the visitor scrolls).

Run after adding or removing photographs, before release.py:

    python3 sitemap.py

Pages marked noindex (classic.html, full.html) are left out on purpose.
"""
import re
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
SITE = "https://kuro.yoso.one/"

works = (ROOT / "assets" / "works.js").read_text(encoding="utf-8")
chapters = works[works.index("CH:"):]
ids = []
for f in re.findall(r'f:\[([^\]]*)\]', chapters):
    for i in re.findall(r'"([^"]+)"', f):
        if i not in ids:
            ids.append(i)

missing = [i for i in ids if not (ROOT / "img" / "full" / f"{i}.jpg").exists()]
if missing:
    raise SystemExit("No image in img/full for: " + ", ".join(missing))

images = "\n".join(
    f"    <image:image><image:loc>{escape(SITE)}img/full/{escape(i)}.jpg</image:loc></image:image>"
    for i in ids
)
xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
  <url>
    <loc>{SITE}</loc>
    <lastmod>{date.today().isoformat()}</lastmod>
{images}
  </url>
</urlset>
"""
(ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
print(f"sitemap.xml: 1 page, {len(ids)} photographs")
