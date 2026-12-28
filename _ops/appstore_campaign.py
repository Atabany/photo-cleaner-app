#!/usr/bin/env python3
"""Rewrite every App Store link to Apple's campaign format so App Analytics attributes
website downloads per page:  https://apps.apple.com/app/apple-store/id<APP>?pt=<provider>&ct=<tag>&mt=8

The provider token (pt) belongs to the developer account (same for all of Mohamed Elatabany's
apps; generated in App Store Connect's campaign link tool). ct ≤ 40 chars, one tag per page.
Run after adding pages; idempotent.
"""
import html, pathlib, re
from urllib.parse import urlencode, urlsplit

ROOT = pathlib.Path(__file__).resolve().parents[1]
APP, PROVIDER = "6746700862", "127826363"


TAG_OVERRIDES = {
    "guides/mass-delete-photos-iphone": "web-g-mass-delete",  # the default would be 31 chars
    "press": "web-press",  # press kit (2026-11-08)
    "compare/photo-cleaner-apps-one-time-purchase": "web-c-onetime",  # (2026-11-08)
    "guides/storage-full-after-deleting-photos-iphone": "web-g-storage-still-full",  # default would be cut at 40 chars (2026-12-03)
    # 2026-12-04 batch: short tags (App Analytics shows them as typed)
    "guides/delete-whatsapp-photos-iphone": "web-g-whatsapp-photos",
    "guides/free-up-icloud-storage-photos": "web-g-icloud-storage-photos",
    "guides/delete-photos-from-iphone-not-icloud": "web-g-iphone-not-icloud",
    "compare/cleanup-app-alternative": "web-c-cleanup-alternative",
    "tools/iphone-video-size-calculator": "web-tool-video-size",
    "tools/how-many-photos-iphone-storage": "web-tool-photo-capacity",
    # 2026-12-06 growth overhaul batch
    "compare/clever-cleaner-alternative": "web-c-clever-cleaner",
    "guides/are-iphone-cleaner-apps-safe": "web-g-cleaner-apps-safe",
    "guides/optimize-iphone-storage-explained": "web-g-optimize-storage",
    "guides/delete-duplicate-photos-android": "web-g-android-duplicates",
    "guides/free-up-android-storage-photos": "web-g-android-storage",
    "tools/photo-cleanup-simulator": "web-tool-cleanup-sim",
    # 2026-12-14 batch
    "guides/free-space-for-ios-update": "web-g-ios-update-space",
    "guides/back-up-iphone-photos-before-deleting": "web-g-backup-before-delete",
    "guides/clean-up-ipad-photos": "web-g-clean-ipad-photos",
    # 2026-12-28
    "guides/delete-hidden-photos-iphone": "web-g-delete-hidden",
}


LANGS = ("fr", "de", "es", "pt", "it", "ja", "ko", "ru", "ar")  # translated copies live in /<lang>/ with the same paths as the English pages


def tag_for(path: pathlib.Path) -> str:
    rel = path.relative_to(ROOT).with_suffix("").as_posix()
    lang, _, rest = rel.partition("/")
    if lang in LANGS:  # web-fr-g-<slug>: same tag as the English page with the language after "web-"
        return ("web-" + lang + "-" + _base_tag(rest)[4:])[:40]
    return _base_tag(rel)


def _base_tag(rel: str) -> str:
    if rel in TAG_OVERRIDES: return TAG_OVERRIDES[rel]
    if rel == "index": return "web-home"
    folder, _, slug = rel.rpartition("/")
    prefix = {"guides": "g", "compare": "c"}.get(folder, "p")
    return f"web-{prefix}-{slug}"[:40]


def main():
    for p in ROOT.rglob("*.html"):
        if p.relative_to(ROOT).as_posix().startswith("_ops"): continue
        def fix(m):
            u = urlsplit(html.unescape(m.group(1)))
            if u.hostname != "apps.apple.com" or APP not in u.path: return m.group(0)
            q = urlencode({"pt": PROVIDER, "ct": tag_for(p), "mt": "8"})
            return 'href="' + html.escape(f"https://apps.apple.com/app/apple-store/id{APP}?{q}", quote=True) + '"'
        s = p.read_text(); n = re.sub(r'href="([^"]+)"', fix, s)
        if n != s: p.write_text(n)
    print("ok")


if __name__ == "__main__":  # importable: _ops/sync_chrome.py reuses tag_for()
    main()
