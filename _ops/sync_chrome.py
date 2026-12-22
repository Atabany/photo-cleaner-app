#!/usr/bin/env python3
"""Copy the shared page chrome (head assets, header, sticky download bar, footer) onto every page
from one template, so the HTML files never drift apart.

    python3 _ops/sync_chrome.py           rewrite every page that is out of date
    python3 _ops/sync_chrome.py --check   change nothing; exit 1 and list pages that are out of date

Template: _ops/chrome/<lang>.html, chosen by the page's <html lang="..."> (falls back to en.html).
In the template a block sits between <!-- block:NAME --> and <!-- /block:NAME -->; on a page the same
block sits between <!-- chrome:NAME --> and <!-- /chrome:NAME -->. Blocks: head, header, footer.
Placeholders in the template:
  {root}  path from the page to the site root: "" for top-level pages, "../" one folder down.
          404.html is served at any depth; its <base href="/"> makes "" correct there too.
  {ct}    the page's App Store campaign tag, from tag_for() in appstore_campaign.py (one tag per page).
Links in the chrome that point at the page itself get aria-current="page".

Google Play (_ops/config.json -> google_play): while "enabled" is false nothing Play-related is written, and any Play
badge from an earlier enabled run is removed. When true, every App Store badge on the page (header, sticky download bar,
footer and every in-page .store-cta) gets Google's official badge for the page's language right after it, both wrapped
in <span class="store-pair">, and the footer's legal line gets Google's trademark sentence. Every visitor sees both
badges on every device (owner rule, 2026-11-26). The badge is generic ("Get it on Google Play" in the page's language):
the Android app's Play title is not final, so nothing names it.

A page without markers (for example one copied from an old version) is migrated: the legacy skip link
and <header class="site-header">, the <footer class="site-footer"> plus its main.js tag, and the
theme-color, icon and stylesheet tags in <head> are replaced by marked blocks. Idempotent.
"""
import html as htmllib
import json
import pathlib
import posixpath
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True  # no _ops/__pycache__ in the published site
sys.path.insert(0, str(ROOT / "_ops"))
from appstore_campaign import tag_for  # noqa: E402

TEMPLATES = ROOT / "_ops" / "chrome"
CONFIG_FILE = ROOT / "_ops" / "config.json"
PLAY = (json.loads(CONFIG_FILE.read_text()).get("google_play") if CONFIG_FILE.exists() else None) or {}

# Google's official badges (play.google.com/intl/en_us/badges, transparent margin trimmed, artwork unmodified):
# file, width/height ratio, and Google's own words on the badge as the label. The App Store badge stays English.
PLAY_BADGES = {
    "en": ("assets/google-play-badge-en.svg", 3.375, "Get it on Google Play"),
    "fr": ("assets/google-play-badge-fr.png", 646 / 192, "Disponible sur Google Play"),
    "de": ("assets/google-play-badge-de.png", 646 / 192, "Jetzt bei Google Play"),
    "es": ("assets/google-play-badge-es.png", 646 / 192, "Disponible en Google Play"),
}
PLAY_LEGAL = {
    "en": "Google Play and the Google Play logo are trademarks of Google LLC.",
    "fr": "Google Play et le logo Google Play sont des marques de Google LLC.",
    "de": "Google Play und das Google Play-Logo sind Marken von Google LLC.",
    "es": "Google Play y el logotipo de Google Play son marcas de Google LLC.",
}
# App Store badge class -> (Play link class, Play image class, displayed badge height in px)
PLAY_SLOTS = {"store-cta": ("store-cta play-cta", "store-badge play-badge", 56),
              "store-badge-sm": ("store-badge-sm play-badge-sm", "", 40),
              "sticky-badge": ("sticky-badge sticky-play", "", 40)}
APPLE_BADGE = r'<a class="(store-cta|store-badge-sm|sticky-badge)" href="(https://apps\.apple\.com/[^"]*)"[^>]*>.*?</a>'
PLAY_PAIR = re.compile(r'<span class="store-pair">(' + APPLE_BADGE.replace("(store-cta|store-badge-sm|sticky-badge)", "(?:store-cta|store-badge-sm|sticky-badge)").replace("(https://", "(?:https://") +
                       r')<a class="[^"]*\b(?:play-cta|play-badge-sm|sticky-play)\b[^"]*" href="https://play\.google\.com/[^"]*"[^>]*>.*?</a></span>', re.S)
BLOCKS = ("head", "header", "footer")
VIEWPORT = '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'


def pages():
    for p in sorted(ROOT.rglob("*.html")):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("_ops/") or re.match(r"google[0-9a-f]+\.html$", rel):
            continue
        yield p, rel


def load_template(lang):
    path = TEMPLATES / f"{lang}.html"
    if not path.exists():
        path = TEMPLATES / "en.html"
    text = path.read_text()
    blocks = {}
    for name in BLOCKS:
        m = re.search(rf"<!-- block:{name} -->\n(.*?)<!-- /block:{name} -->", text, re.S)
        if not m:
            sys.exit(f"{path.name}: missing block:{name}")
        blocks[name] = m.group(1)
    return blocks


def mark_current(html, rel):
    """Add aria-current="page" to chrome links that resolve to this page (not to #fragments)."""
    here = posixpath.dirname(rel)

    def fix(m):
        href = m.group(1)
        if "#" in href or "://" in href or "aria-current" in m.group(0):
            return m.group(0)
        target = posixpath.normpath(posixpath.join(here, href))
        return m.group(0) + ' aria-current="page"' if target == rel else m.group(0)

    return re.sub(r'<a (?:class="[^"]*" )?href="([^"]+)"', fix, html)


LANG_NAMES = (
    ("en", "English"),
    ("fr", "Français"),
    ("de", "Deutsch"),
    ("es", "Español"),
    ("pt", "Português"),
    ("it", "Italiano"),
    ("ja", "日本語"),
    ("ko", "한국어"),
    ("ru", "Русский"),
    ("ar", "العربية"),
)


def lang_links(rel, root):
    """{langs}: the same page in each language (that language's home page when it has no copy)."""
    first, _, rest = rel.partition("/")
    here, base = (first, rest) if first in dict(LANG_NAMES) and first != "en" else ("en", rel)
    items = []
    for code, name in LANG_NAMES:
        prefix = "" if code == "en" else code + "/"
        target = prefix + base if (ROOT / (prefix + base)).exists() else prefix + "index.html"
        cur = ' aria-current="true"' if code == here else ""
        items.append(f'<a href="{root}{target}" lang="{code}" hreflang="{code}"{cur}>{name}</a>')
    return '<p class="langs">' + " · ".join(items) + "</p>"


def render(block, rel):
    root = "../" * rel.count("/")
    out = block.replace("{root}", root).replace("{ct}", tag_for(ROOT / rel))
    out = mark_current(out, rel)
    if rel == "index.html":
        out = out.replace("assets/main.js?v=7", "assets/main.js?v=8")
    return out.replace("{langs}", lang_links(rel, root))


def migrate(s, name, rel):
    """Wrap legacy (unmarked) chrome in markers so the normal replacement can run."""
    start, end = f"<!-- chrome:{name} -->", f"<!-- /chrome:{name} -->"
    if name == "head":
        head_end = s.find("</head>")
        head = s[:head_end]
        legacy = (r'<meta name="theme-color"[^>]*>\n?', r'<link rel="icon"[^>]*>\n?',
                  r'<link rel="apple-touch-icon"[^>]*>\n?')
        sheet = re.search(r'<link rel="stylesheet" href="[^"]*style\.css[^"]*">\n?', head)
        anchor = sheet.start() if sheet else head_end
        before, after = head[:anchor], head[anchor:]
        for pat in legacy:
            before, after = re.sub(pat, "", before), re.sub(pat, "", after)
        after = re.sub(r'<link rel="stylesheet" href="[^"]*style\.css[^"]*">\n?', "", after, count=1)
        return before + f"{start}\n{end}\n" + after + s[head_end:]
    if name == "header":
        pat = r'(?:<a class="skip" href="#main">Skip to content</a>\s*)?<header class="site-header">.*?</header>\n?'
    else:
        pat = (r'(?:<div class="sticky-cta">.*?</div>\s*)?<footer class="site-footer">.*?</footer>'
               r'(?:\s*<script src="[^"]*main\.js[^"]*" defer></script>)?\n?')
    m = re.search(pat, s, re.S)
    if not m:
        sys.exit(f"{rel}: no chrome:{name} markers and no legacy {name} to migrate")
    return s[:m.start()] + f"{start}\n{end}\n" + s[m.end():]


def play_link(ct):
    """The Play listing with the page's campaign tag as the install referrer (Play Console acquisition reports)."""
    referrer = f"utm_source=getphotocleaner.com&utm_medium=web&utm_campaign={ct}"
    return PLAY["url"] + "&referrer=" + referrer.replace("=", "%3D").replace("&", "%26")


def apply_play(s, rel, lang):
    """Remove every Google Play badge and trademark line, then add them back when google_play.enabled is true."""
    s = PLAY_PAIR.sub(lambda m: m.group(1), s)
    for line in PLAY_LEGAL.values():
        s = s.replace(" " + line + "</p>", "</p>")
    if not PLAY.get("enabled"):
        return s
    root = "../" * rel.count("/")
    src, ratio, label = PLAY_BADGES.get(lang, PLAY_BADGES["en"])

    def pair(m):
        link_class, img_class, h = PLAY_SLOTS[m.group(1)]
        ct = (re.search(r"[?&](?:amp;)?ct=([A-Za-z0-9_-]+)", m.group(2)) or [None, "web"])[1]
        img_cls = f' class="{img_class}"' if img_class else ""
        play = (f'<a class="{link_class}" href="{htmllib.escape(play_link(ct), quote=True)}" aria-label="{label}">'
                f'<img{img_cls} src="{root}{src}" width="{round(h * ratio)}" height="{h}" alt="{label}"></a>')
        return f'<span class="store-pair">{m.group(0)}{play}</span>'

    s = re.sub(APPLE_BADGE, pair, s, flags=re.S)
    return re.sub(r'(<p class="legal">.*?)</p>', lambda m: m.group(1) + " " + PLAY_LEGAL.get(lang, PLAY_LEGAL["en"]) + "</p>", s, count=1, flags=re.S)


def sync(s, rel):
    lang = (re.search(r'<html[^>]*\blang="([^"]+)"', s) or [None, "en"])[1].split("-")[0]
    blocks = load_template(lang)
    s = re.sub(r'<meta name="viewport" content="[^"]*">', VIEWPORT, s, count=1)
    for name in BLOCKS:
        start, end = f"<!-- chrome:{name} -->", f"<!-- /chrome:{name} -->"
        if start not in s:
            s = migrate(s, name, rel)
        i, j = s.index(start) + len(start), s.index(end)
        s = s[:i] + "\n" + render(blocks[name], rel) + s[j:]
    return apply_play(s, rel, lang)


def main():
    check = "--check" in sys.argv
    stale = []
    for p, rel in pages():
        s = p.read_text()
        n = sync(s, rel)
        if n != s:
            stale.append(rel)
            if not check:
                p.write_text(n)
    if check:
        if stale:
            print("chrome out of date (run python3 _ops/sync_chrome.py):\n  " + "\n  ".join(stale))
            sys.exit(1)
        print("chrome OK")
    else:
        print(f"chrome synced: {len(stale)} page(s) updated")


if __name__ == "__main__":
    main()
