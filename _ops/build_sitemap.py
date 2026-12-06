#!/usr/bin/env python3
"""Generate sitemap.xml with xhtml:link hreflang alternates for every indexable HTML page."""
import pathlib
import re
from datetime import date
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "_ops"))
import hreflang

BASE = "https://getphotocleaner.com/"
TODAY = date.today().isoformat()


def existing_lastmods():
    p = ROOT / "sitemap.xml"
    if not p.exists():
        return {}
    s = p.read_text()
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", s))


def priority_for(rel):
    if rel == "index.html":
        return "1.0"
    if rel.endswith("/index.html"):
        return "0.9"
    if rel.startswith(("guides/", "compare/", "tools/")):
        return "0.8"
    if rel in ("support.html", "about.html", "press.html"):
        return "0.7"
    if rel in ("privacy.html", "terms.html"):
        return "0.6"
    if "/guides/" in rel or "/compare/" in rel or "/tools/" in rel:
        return "0.7"
    return "0.5"


def main():
    old = existing_lastmods()
    pages = []
    for p in sorted(ROOT.rglob("*.html")):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("_ops/") or re.match(r"google[0-9a-f]+\.html$", rel) or rel == "404.html":
            continue
        html = p.read_text()
        if re.search(r'<meta name="robots"[^>]*noindex', html):
            continue
        pages.append((rel, html))

    lines = [
        "<?xml version='1.0' encoding='utf-8'?>",
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for rel, html in pages:
        u = hreflang.url(rel)
        m = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"', html)
        lm = m.group(1) if m else old.get(u, TODAY)
        _, base = hreflang.base_rel(rel)
        have = [("en", base)] + [(l, f"{l}/{base}") for l in hreflang.LANGS if (ROOT / l / base).exists()]
        lines.append("  <url>")
        lines.append(f"    <loc>{u}</loc>")
        lines.append(f"    <lastmod>{lm}</lastmod>")
        lines.append(f"    <priority>{priority_for(rel)}</priority>")
        if len(have) >= 2:
            for code, r in have:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{hreflang.url(r)}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{hreflang.url(base)}"/>')
        lines.append("  </url>")
    lines.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")
    print(f"sitemap.xml written: {len(pages)} URLs (with xhtml:link hreflang)")


if __name__ == "__main__":
    main()
