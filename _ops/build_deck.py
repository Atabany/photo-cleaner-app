#!/usr/bin/env python3
"""Photos for the home page's swipe demo (assets/deck/*.webp, 3:4, 600x800 and 360x480).

Source: the onboarding films' CC0 library in the app repo (~/indie/PhotoCleaner/Tools/Motion/public/onb2,
CREDITS.tsv there). Modest imagery only (owner rule, 2026-11-28): pets, food, nature and drawn screenshots,
no people. Re-run after changing DECK; the order here is the deck order on the page (top card first)."""
from pathlib import Path
from PIL import Image, ImageFilter
SRC = Path.home() / 'indie/PhotoCleaner/Tools/Motion/public/onb2'
OUT = Path(__file__).resolve().parent.parent / 'assets/deck'
# name: (source, focus x 0..1 for the portrait crop)
DECK = {
    'receipt':   ('shots/receipt.jpg', .5),
    'cat':       ('hero/orange_cat.jpg', .5),
    'blurry':    ('blur/beagle.jpg', .5),
    'lake':      ('hero/lake_mtn.jpg', .55),
    'video':     ('hero/waterfall.jpg', .42),
    'meme':      ('shots/meme.jpg', .5),
    'pancakes':  ('hero/pancakes.jpg', .55),
    'ticket':    ('shots/ticket.jpg', .5),
}
OUT.mkdir(parents=True, exist_ok=True)
for name, (src, fx) in DECK.items():
    im = Image.open(SRC / src).convert('RGB')
    w, h = im.size
    tw = min(w, round(h * 3 / 4)); th = round(tw * 4 / 3)
    if th > h: th = h; tw = round(th * 3 / 4)
    x = max(0, min(w - tw, round(w * fx - tw / 2))); y = (h - th) // 2
    im = im.crop((x, y, x + tw, y + th))
    for W, q in ((600, 74), (360, 72)):
        out = im.resize((W, W * 4 // 3), Image.LANCZOS)
        out.save(OUT / f'{name}-{W}.webp', 'WEBP', quality=q, method=6)
    print(name, (OUT / f'{name}-600.webp').stat().st_size // 1024, 'KB')
