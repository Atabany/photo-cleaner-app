# Website operations (getphotocleaner.com)

The full brief is `SEO-PLAYBOOK.md` (facts, weekly routine, shared chrome, design); translations follow `I18N.md`. Every
change ends with `python3 _ops/sync_chrome.py`, `python3 _ops/appstore_campaign.py`, `python3 _ops/hreflang.py` and
`python3 _ops/validate.py`, which must print `OK`.

## Google Play badge (off until the Android app is live)

`_ops/config.json`:

```json
{"google_play": {"enabled": false, "url": "https://play.google.com/store/apps/details?id=com.atabany.photocleaner"}}
```

While `enabled` is false, no page carries a Play link, badge or `.store-pair` wrapper (`validate.py` checks it), so the site
looks exactly as it does without the feature. To switch it on once the app is live on Google Play:

1. Open the Play URL in a browser and check it shows the published app.
2. Set `"enabled": true` in `_ops/config.json`.
3. `python3 _ops/sync_chrome.py && python3 _ops/validate.py` (must print OK). Check the English, French, German and Spanish
   home pages and a guide at 390 px and 1280 px, and the sticky download bar on a phone after scrolling.
4. Read the copy that says "iPhone and iPad" (hero, fact blocks, FAQ, footer identity line, llms.txt, in all four languages)
   and decide with the owner what to say about Android. Never name an Android app title until the owner confirms it: the
   Play title is not final.
5. Commit, push, mirror `site/` in `~/indie/PhotoCleaner`, and ping IndexNow for the changed URLs.

What the switch does (all in `sync_chrome.py`, so `sync_chrome.py --check` and `validate.py` catch drift): every App Store
badge on every page (header, sticky download bar, footer, and every in-page `.store-cta` call to action) gets Google's
official badge in the page's language right after it, the two wrapped in `<span class="store-pair">`, App Store first and at
the same height; the footer's legal line gets Google's trademark sentence in that language. Every visitor sees both badges
on every page and device (owner rule, 26 November 2026); a device flag may only reorder them or add a desktop QR code, never
hide one, and `validate.py` fails if `assets/style.css` hides a store badge. On phones the header puts the pair on its own
row and the sticky bar drops its text line (and, under 390 px, its icon) to fit both badges.

The badge is generic, Google's own words in each language ("Get it on Google Play", "Disponible sur Google Play", "Jetzt bei
Google Play", "Disponible en Google Play") as both its label and alt text. Artwork: Google's official badges from
play.google.com/intl/en_us/badges (`assets/google-play-badge-en.svg`, the same file as the Photo Print site, and
`assets/google-play-badge-{fr,de,es}.png` with only the transparent margin trimmed). Links carry the page's App Store
campaign tag as the Play install referrer (`referrer=utm_source=getphotocleaner.com&utm_medium=web&utm_campaign=<ct>`), read
in Play Console's acquisition reports. Switching it back off removes everything again.

In-text links to the app ("<a>Photo Cleaner</a> groups duplicate…") stay App Store links; they are not badges.
