#!/usr/bin/env python3
"""Validate the static site before publishing. Prints OK or a list of problems (exit 1).

Checks: internal links/assets resolve; JSON-LD parses; one <h1>; title ≤ 60 and meta description
≤ 155; canonical points at https://getphotocleaner.com/; every indexable page is in sitemap.xml
and llms.txt; images have alt/width/height; banned strings; free-tier wording; shared chrome
(header, footer, sticky bar, head assets) present and identical to _ops/chrome/<lang>.html.
"""
import json, pathlib, re, sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "_ops"))
import sync_chrome  # noqa: E402
import hreflang  # noqa: E402

LANGS = hreflang.LANGS
PAGE_LANG = lambda rel: rel.split('/')[0] if rel.split('/')[0] in LANGS else 'en'
BASE = "https://getphotocleaner.com/"
BANNED = [r"swift ?sweep", r"\bclarity\b", r"ai-powered", r"\$\d", r"\d ?€", r"€ ?\d", r"50 (free )?deletions", r"per week", r"every week"]
problems = []
# Google Play (_ops/config.json; sync_chrome.py writes the badges). Off: no Play link, badge or pair on any page.
# On: every App Store badge has Google's badge beside it in one .store-pair, plus the trademark line (owner rule
# 2026-11-26: every visitor sees both store badges on every page and device).
PLAY = json.loads((ROOT / "_ops" / "config.json").read_text()).get("google_play") or {}
APPLE_BADGES = r'<a class="(?:store-cta|store-badge-sm|sticky-badge)" href="https://apps\.apple\.com/'
PLAY_BADGES = r'<a class="[^"]*\b(?:play-cta|play-badge-sm|sticky-play)\b[^"]*" href="https://play\.google\.com/store/apps/details\?id=com\.atabany\.photocleaner&amp;referrer='


class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.links = []; self.imgs = []; self.h1 = 0; self.title = ""; self.in_title = False
        self.desc = None; self.canon = None; self.ld = []; self.in_ld = False; self.buf = ""; self.noindex = False

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ("a", "link") and a.get("href"): self.links.append(a["href"])
        if tag in ("img", "script", "source", "video") and (a.get("src") or a.get("poster")):
            self.links.append(a.get("src") or a.get("poster"))
        if tag == "img": self.imgs.append(a)
        if tag == "h1": self.h1 += 1
        if tag == "title": self.in_title = True
        if tag == "meta" and a.get("name") == "description": self.desc = a.get("content", "")
        if tag == "meta" and a.get("name") == "robots" and "noindex" in a.get("content", ""): self.noindex = True
        if tag == "link" and a.get("rel") == "canonical": self.canon = a.get("href")
        if tag == "script" and a.get("type") == "application/ld+json": self.in_ld = True; self.buf = ""

    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "script" and self.in_ld: self.ld.append(self.buf); self.in_ld = False

    def handle_data(self, d):
        if self.in_title: self.title += d
        if self.in_ld: self.buf += d


sitemap = (ROOT / "sitemap.xml").read_text()
llms = (ROOT / "llms.txt").read_text()
for f in sorted(ROOT.rglob("*.html")):
    rel = f.relative_to(ROOT).as_posix()
    if rel.startswith("_ops/") or re.match(r"google[0-9a-f]+\.html", rel): continue
    html = f.read_text(); p = P(); p.feed(html)
    for href in p.links:
        if re.match(r"^(https?:|mailto:|tel:|#|data:)", href): continue
        target = (ROOT / href.split("#")[0].split("?")[0]) if href.startswith("/") else (f.parent / href.split("#")[0].split("?")[0])
        if href.startswith("/"): target = ROOT / href.lstrip("/").split("#")[0].split("?")[0]
        if target.is_dir(): target = target / "index.html"
        if not target.exists(): problems.append(f"{rel}: broken link {href}")
    for raw in p.ld:
        try: json.loads(raw)
        except Exception as e: problems.append(f"{rel}: JSON-LD invalid ({e})")
    try:
        if sync_chrome.sync(html, rel) != html:
            problems.append(f"{rel}: shared chrome missing or out of date (run python3 _ops/sync_chrome.py)")
    except SystemExit as e:
        problems.append(f"{rel}: {e}")
    if hreflang.sync(html, rel) != html:
        problems.append(f"{rel}: hreflang block missing or out of date (run python3 _ops/hreflang.py)")
    lang = PAGE_LANG(rel)
    m = re.search(r'<html[^>]*\blang="([^"]+)"', html)
    if not m or m.group(1).split("-")[0] != lang: problems.append(f"{rel}: <html lang> should be {lang}")
    if lang != "en" and not (ROOT / rel.split("/", 1)[1]).exists(): problems.append(f"{rel}: no English page at the same path")
    if lang != "en" and rel != "404.html":
        og = dict(re.findall(r'<meta property="(og:url|og:locale)" content="([^"]*)"', html))
        if og.get("og:url") != p.canon: problems.append(f"{rel}: og:url differs from the canonical")
        og_map = {"fr": "fr_FR", "de": "de_DE", "es": "es_ES", "pt": "pt_BR", "it": "it_IT", "ja": "ja_JP", "ko": "ko_KR", "ru": "ru_RU", "ar": "ar_SA"}
        if og.get("og:locale") != og_map[lang]: problems.append(f"{rel}: og:locale should match {lang}")
        if f'"inLanguage": "{lang}"' not in html: problems.append(f"{rel}: JSON-LD has no inLanguage {lang}")
    apple, play = len(re.findall(APPLE_BADGES, html)), len(re.findall(PLAY_BADGES, html))
    if not PLAY.get("enabled"):
        # The app's Play listing or badge only: the terms may link Google Play's own terms and subscriptions page.
        if "play.google.com/store/apps/details" in html or "google-play-badge" in html or "store-pair" in html:
            problems.append(f"{rel}: Google Play shown while google_play.enabled is false (run python3 _ops/sync_chrome.py)")
    else:
        if apple != play or html.count('<span class="store-pair">') != apple:
            problems.append(f"{rel}: {apple} App Store badges, {play} Google Play badges; each needs its pair (run python3 _ops/sync_chrome.py)")
        if sync_chrome.PLAY_LEGAL.get(lang, sync_chrome.PLAY_LEGAL["en"]) not in html:
            problems.append(f"{rel}: Google Play badge without Google's trademark line")
    if rel == "404.html" or p.noindex: continue
    if p.h1 != 1: problems.append(f"{rel}: {p.h1} <h1> elements")
    if not p.title or len(p.title.strip()) > 60: problems.append(f"{rel}: title length {len(p.title.strip())}")
    if not p.desc or len(p.desc) > 155: problems.append(f"{rel}: meta description length {len(p.desc or '')}")
    url = BASE + re.sub(r"(^|/)index\.html$", r"\1", rel)
    if p.canon != url: problems.append(f"{rel}: canonical {p.canon} != {url}")
    if url not in sitemap: problems.append(f"{rel}: missing from sitemap.xml")
    if lang == "en" and rel != "index.html" and url not in llms and rel not in llms: problems.append(f"{rel}: missing from llms.txt")
    for img in p.imgs:
        for k in ("alt", "width", "height"):
            if k not in img: problems.append(f"{rel}: <img {img.get('src')}> missing {k}")
    text = re.sub(r"<[^>]+>", " ", html).lower()
    for b in BANNED:
        if re.search(b, text): problems.append(f"{rel}: banned/outdated phrase /{b}/")

# Every guide and comparison must be linked from every page's footer, in the page's own language.
def content(prefix):
    return sorted(f.relative_to(ROOT).as_posix() for d in ("guides", "compare") for f in (ROOT / prefix / d).glob("*.html"))
for f in sorted(ROOT.rglob("*.html")):
    rel = f.relative_to(ROOT).as_posix()
    if rel.startswith("_ops/") or re.match(r"google[0-9a-f]+\.html", rel): continue
    lang = PAGE_LANG(rel)
    footer = f.read_text().split("<footer", 1)[-1]
    for c in content("" if lang == "en" else lang):
        if "/" + c + '"' not in footer.replace('href="', 'href="/'): problems.append(f"{rel}: footer does not link {c}")

for txt in ("llms.txt", "llms-full.txt", "robots.txt"):
    t = (ROOT / txt).read_text().lower()
    for b in BANNED:
        if re.search(b, t): problems.append(f"{txt}: banned/outdated phrase /{b}/")

if PLAY.get("enabled"):
    if not PLAY.get("url", "").startswith("https://play.google.com/store/apps/details?id=com.atabany.photocleaner"):
        problems.append("_ops/config.json: google_play.url is not com.atabany.photocleaner on Google Play")
    for src, _, _ in sync_chrome.PLAY_BADGES.values():
        if not (ROOT / src).exists(): problems.append(f"missing {src}")
else:
    for txt in ("llms.txt", "llms-full.txt"):
        if "play.google.com" in (ROOT / txt).read_text(): problems.append(f"{txt}: names Google Play while google_play.enabled is false")
css = (ROOT / "assets" / "style.css").read_text()
for sels, body in re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css, flags=re.S)):
    if re.search(r"display:\s*none|visibility:\s*hidden", body):
        for sel in sels.split(","):
            last = re.sub(r":not\([^)]*\)", "", re.split(r"\s*[\s>+~]\s*", sel.strip())[-1])
            if re.search(r"\.(?:store-pair|store-cta|play-cta|store-badge-sm|play-badge-sm|sticky-badge|sticky-play|store-badge|play-badge)(?![\w-])", last):
                problems.append(f"assets/style.css: '{sel.strip()}' hides a store badge; every visitor sees both")

# The worldwide App Store rating is the same everywhere (_ops/rating.py; owner, 2026-12-01).
import rating  # noqa: E402
if rating.STATE.exists():
    for f in rating.apply(json.loads(rating.STATE.read_text()), check=True):
        problems.append(f"{f}: rating differs from _ops/rating.json (python3 _ops/rating.py --apply)")
else:
    problems.append("_ops/rating.json missing (python3 _ops/rating.py)")

if problems:
    print("\n".join(problems)); sys.exit(1)
print("OK")
