# getphotocleaner.com — weekly SEO & AI-visibility playbook

Read this whole file before changing the site. It is the brief for the weekly content routine and
for any human editing the site. Goal: rank for high-intent iPhone photo-cleanup queries and be the
page ChatGPT, Perplexity, Gemini, Claude and Copilot quote and recommend.

## Facts (single source of truth — never contradict, never invent)

- App: **Photo Cleaner** (App Store: "Photo Cleaner: Swipe Cleanup"), by Mohamed Elatabany.
- Identity (name collision): several other App Store apps are also called "Photo Cleaner", and AI
  assistants mix them up. The full identity line is **Photo Cleaner: Swipe Cleanup by Mohamed
  Elatabany (App Store id 6746700862)**. It appears once in the home fact block (row "App") and once
  in the shared footer; the home JSON-LD MobileApplication has `name` "Photo Cleaner: Swipe Cleanup",
  `alternateName` "Photo Cleaner" and `sameAs` https://apps.apple.com/app/id6746700862; the hero
  eyebrow uses the full name; llms.txt and llms-full.txt use the same wording. The logo stays
  "Photo Cleaner".
  App Store links: always Apple's campaign format `https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&ct=<tag>&mt=8`
  — run `python3 _ops/appstore_campaign.py` after adding a page (sets one tag per page; App Analytics
  → Sources → Web/Campaigns attributes downloads, after Apple's privacy thresholds).
- iPhone and iPad, iOS 17 or later. Languages (10, per the App Store lookup `languageCodesISO2A`): EN, FR, DE, IT, JA, KO, PT, RU, ZH-Hans, ES.
- Swipe left to delete, right to keep. Nothing is deleted until you review the **Trash Bin** and
  confirm in the iOS dialog; then iOS keeps items in **Recently Deleted** for 30 days.
- Similars / Duplicates (groups near-identical shots, marks the best one), Blur Detection
  (on-device), Largest Files (big 4K videos first), Screenshots, Videos, Live Photos, Bursts,
  Favorites, messaging-app albums, Memory Lane (by month), Today's Throwback, stats & streaks.
- 100% on-device: no account, no photo uploads, no ads, works offline (purchases go through RevenueCat).
- Free to download; **100 free deletions (one-time allowance)**. Pro: unlimited deletions and premium
  tools; weekly, yearly (no free trial) and a one-time lifetime option.
- Rating: the **worldwide** App Store rating (owner, 1 December 2026: "the global number for all users"): every
  storefront's count summed, the average weighted by count. Run `python3 _ops/rating.py` (looks up all storefronts,
  writes `_ops/rating.json`, rewrites every page: `.r-avg` / `.r-count` spans, the facts `<dd>`, the home JSON-LD,
  llms.txt and llms-full.txt). `validate.py` fails if any page shows another number. Never type the count by hand,
  never round it up. 1 December 2026: 4.6 from 123 ratings in 175 storefronts (the US alone: 35).
- Pro is sold as weekly or yearly subscriptions **and a one-time lifetime purchase**; say both wherever the
  price model appears (the lifetime angle is the one ChatGPT already cites us for, TASKS 2026-11-08).
- **Never**: print prices; claim "AI-powered"; invent stats, reviews, awards, press; mention
  "SwiftSweep" or the developer's other app ("Clarity"); promise results ("free 50 GB").

## Weekly task (one page per week, quality over volume)

1. Pick the top `todo` topic in `_ops/topics.md` (or a better one you can justify from real search
   demand: "People also ask", Reddit/Apple Community questions, Google autocomplete). Skip anything
   already covered by an existing page (check titles in sitemap.xml) — improve that page instead.
2. Write the page as `guides/<slug>.html` (or `compare/<slug>.html` for comparisons) by copying the
   structure of an existing guide (`guides/delete-blurry-photos-iphone.html`): breadcrumb,
   `aside.facts` fact block, Smart App Banner meta, OG/Twitter tags, canonical
   `https://getphotocleaner.com/<path>`, Article JSON-LD (author Mohamed Elatabany,
   datePublished/dateModified = today), visible "Updated <Month YYYY>". Keep the three shared-chrome
   blocks of the copied page exactly where they are, markers included: `<!-- chrome:head -->` in
   `<head>`, `<!-- chrome:header -->` right after `<body>`, `<!-- chrome:footer -->` right after
   `</main>` (each with its `<!-- /chrome:... -->`). Never edit inside them; see "Shared chrome".
3. Content rules:
   - Answer the query in the first 2–3 sentences (this is what AI assistants quote).
   - Built-in iOS method first (accurate steps for iOS 17/18/26, real menu names), then where
     Photo Cleaner helps. Honest: say when the built-in way is enough.
   - 800–1,300 words, H2/H3 question-style headings, numbered steps, a short FAQ (3–5 Q&As) at the end.
   - Unique `<title>` ≤ 60 chars with the main query; meta description ≤ 155 chars.
   - Add the new page to the footer Guides (or Compare) list of **every** page, same order everywhere;
     `validate.py` fails until every footer links every guide and comparison.
   - 3+ internal links to related guides, and add a link TO the new page from 2+ existing pages
     (related-guides lists), from index.html's guides section, and from the footer's Guides list in
     `_ops/chrome/en.html` (then run `python3 _ops/sync_chrome.py`).
   - No keyword stuffing, no fluff, no fake numbers. Cite Apple Support URLs for iOS steps.
4. Update `sitemap.xml` (new URL, lastmod today; bump lastmod of pages you edited), `llms.txt`
   (one line: title + URL + one-sentence summary) and `llms-full.txt` (condensed version).
5. Run `python3 _ops/sync_chrome.py`, `python3 _ops/appstore_campaign.py`, then
   `python3 _ops/validate.py` — fix everything until it prints `OK` (it also fails when a page's
   shared chrome is missing or differs from the template).
6. Mark the topic `done (YYYY-MM-DD, path)` in `_ops/topics.md`; add 2 new well-justified topics to
   the backlog if it has fewer than 8 `todo`s.
7. Commit to `main` with message `content: <page title>` and push. GitHub Pages deploys it.
8. Run `sh _ops/indexnow.sh <new-url> <every-edited-url>` to notify Bing/Yandex/Seznam/Naver.

## Quarterly (the routine does this on the first Monday of Jan/Apr/Jul/Oct)

- Re-check every guide's iOS steps against the current iOS version; fix and bump dateModified.
- Re-check `compare/` pages against competitors' current App Store pages; "—" when unsure.

## Shared chrome (header, footer, download bar, head assets)

Every page shares one template, `_ops/chrome/en.html`, with three blocks:
- `head`: theme-color, favicon, apple-touch-icon and `assets/style.css?v=N`.
- `header`: skip link and site header (logo, Guides, wider-screen links, App Store badge).
- `footer`: the sticky download bar (phones), the footer (all guides, comparisons, About links and
  the identity line) and `assets/main.js?v=N`.

`python3 _ops/sync_chrome.py` copies each block between `<!-- chrome:NAME -->` and
`<!-- /chrome:NAME -->` on every page, fills `{root}` ("" or "../") and `{ct}` (the page's campaign
tag, from `tag_for()` in `appstore_campaign.py`), and adds `aria-current="page"` to links to the page
itself. `--check` changes nothing and exits 1 when a page is out of date; `validate.py` runs the same
check. To change the nav, footer or a version number: edit the template, run the sync, validate.
Bump `?v=` in the template whenever style.css or main.js changes (GitHub Pages caches 10 minutes).
A page without markers (copied from an old version) is migrated automatically: its legacy
`<header class="site-header">`, `<footer class="site-footer">` and head tags become marked blocks.
Localization later: add `_ops/chrome/<lang>.html` with the same block names; the sync picks the
template from the page's `<html lang>` and falls back to `en.html`.

Google Play badges are part of the same sync: `_ops/config.json` → `google_play.enabled` (false until the Android app is
live). When true, `sync_chrome.py` pairs every App Store badge with Google's localized badge and adds Google's trademark line;
when false it writes nothing Play-related. How to switch it on: `_ops/README.md`. The Android app's Play title is not final:
never write one; the badge stays generic ("Get it on Google Play").

## Design (the app's calm look, since 1 December 2026)

Matches the app since 2.7.0: flat navy page (`--bg` #0B1024), hairline cards (`--card`, `--line`), white primary marks
(`.btn` is white with ink text), photos as the only colour, pink #F25CB0 = delete, blue = keep. **No gradients, glows,
sparkles or purple/lavender anywhere** (owner, 28 November 2026: they read as "AI slop"). Links are white, underlined.
Main CTAs are `.store-cta`: app icon plus Apple's official badge, unmodified, never under 40 px tall; the French, German
and Spanish pages use Apple's localized badges (`assets/app-store-badge-{fr,de,es}.svg`, from
tools.applemediaservices.com). System fonts only: rounded for headings, SF/system text for body.

**Home hero (mobile first, owner 1 December 2026: "the first glance is top … catchy and hooky", "we need tons of
downloads").** Written by `_ops/build_hero.py` for all four languages (edit its STRINGS, then run it and
`_ops/rating.py --apply`). Phone order: worldwide rating pill → "Photo Cleaner: Swipe Cleanup" kicker and a two-line
headline (the store's approved frame-1 line in fr/de/es) → App Store button → a swipeable photo deck → lead and chips.
The deck (`initDeck` in `assets/main.js`) works like the app: drag or tap, pink trash stamp / blue heart stamp, a
"freed" counter, an end card with a second App Store button. A two-second demo plays once when it comes into view
(keep the cat, delete the receipt), never with Reduce Motion or after a touch. Photos: `_ops/build_deck.py` (CC0
pets, food, nature and drawn screenshots from the onboarding films; no people, modest imagery rule). Reviews come
right after the hero.

## Home media (refresh after a new App Store release)

- Hero video: the App Store preview re-encoded for the web, no audio, under ~1.5 MB:
  `ffmpeg -i app-preview-en.mp4 -an -vf "scale=540:1170:flags=lanczos,format=yuv420p" -c:v libx264
  -profile:v high -level 4.0 -preset slow -crf 26 -maxrate 800k -bufsize 1600k -g 60
  -movflags +faststart assets/app-preview-540.mp4`. Poster: the frame at 2.2 s as
  `assets/app-preview-poster-{360,540}.webp`; the page plays from `#t=2.2` so poster and video match.
  `main.js` fetches the video only after load and while the phone is on screen; reduced motion,
  Save-Data and 2G keep the poster with a Play button; `pagehide` drops the video so the page can
  enter the back/forward cache. Without JS the poster shows.
- Screenshots: each 1320x2868 store frame as `assets/store/NN-<slug>-{360,720}.webp` (the strip and
  the JSON-LD `screenshot` list use them). Feature-card phones: crop x 108-1212, y 622-2100 of the
  frame, rounded top corners (r 142), bottom 28% fading to transparent, saved as
  `assets/store/phone-<name>-{360,720}.webp`. Keep old files; JSON-LD and other pages reference them.

## OG image

`assets/og-2026-11.png` (1200x630) is rendered from `_ops/og/og-2026-11.html` (app icon, phone
cut-outs, headline, official badge) by a headless Chrome screenshot at a 1200x630 viewport, DPR 1.
The home page's og:image and twitter:image point at it; other pages still use `assets/og.png`.

## Never

- Never delete or rename existing URLs (they rank). Never change CNAME, BingSiteAuth.xml,
  google*.html, the IndexNow key file, or robots.txt bot rules.
- Never add tracking scripts, ads, external JS, or Google Fonts.

## Growth batch — 18 October 2026

Prepared `about.html` and `tools/storage-calculator.html`; run `_ops/build_growth_tools.py` then `_ops/validate.py`. New pages and author/tool links use valid per-page campaigns. The deployment was based on the current public main branch and retains the existing Recently Deleted guide. Private app source has pre-existing edits; do not overwrite this checkout wholesale from that older source site.

The existing large-video guide was also refined for observed Search Console queries about sorting iPhone videos by file size. Its URL is preserved; title, direct answer and modification date reflect this review. Query observations are small-sample evidence, not search-volume estimates.

## 2026-11-04 — mass delete guide

Owner asked for one new guide. Added `guides/mass-delete-photos-iphone.html` from the `todo` backlog: how to select and delete many photos at once. The closest pages cover one category (screenshots), a daily swipe habit (camera roll) or the follow-up step (Recently Deleted); none answers the general selection question. Choosing it is editorial judgment: no Search Console query or search volume was read for this run.

Contents: Select plus drag steps per iOS version, a table of which grid to delete from, iCloud and Shared Library checks, getting the storage back, when drag-select is the wrong tool, exact app steps and a free-limit worked example (100 allowance, 40 used, 250 in the Trash Bin: Select All selects 60, 190 stay). Article, BreadcrumbList and FAQPage JSON-LD match the visible text. Campaign tag `web-g-mass-delete` is set through `TAG_OVERRIDES` in `appstore_campaign.py` because the default would be 31 characters.

Sources checked 4 November against the iOS 27, 26, 18 and 17 editions: Apple's iPhone guide (delete or hide photos, media types), Photos for Mac (delete, album versus Smart Album) and iCloud.com (shared libraries). Only the iOS 17 edition mentions dragging for Delete (iOS 18 mentions it for Hide), and no edition documents Select All for the Library, so the page says that rather than asserting either way for every screen. Command-A on Mac is standard behavior, not from those pages. App labels checked in `TrashBinScreen.swift`, Home views and `Localizable.strings` at build 58 (2.2.0). Live lookup: 2.2.0, 4.6 from 35 US ratings, unchanged.

Linked from the home guide cards and home footer, and from the camera roll, screenshots and Recently Deleted guides. The other pages' footer lists were left alone. The table uses inline `min-width:0` and `white-space:normal` on this page because the shared table CSS hides two of three columns at 390 px; other tables keep the shared rule.

Verified: validator OK, desktop 1280 and true 390 px read, no horizontal overflow. Commit `a286b7a` deployed through pages-build-deployment; changed pages return 200 and the checked files match the commit byte for byte. IndexNow HTTP 200 for 5 URLs (received, not proof of indexing).

Known issues, not changed: `guides/recently-deleted-photos-iphone.html` has a footer link labelled "Delete blurry photos on iPhone" that points to itself. Open owner decision: the site shows 4.6 from 35 US ratings (lookup rule above), while the app repo recorded a rule on 2026-10-22 to show the App Store Connect global value (4.7 from 118 as of 2026-10-04). This run did not choose between them.

Source flow: this repo was ahead of `site/` in the app repo, so the guide was written here and `site/` was then mirrored from it. Edit here or in `site/`, then copy across in the same run.

## 2026-11-08 — press kit and one-time purchase comparison

Owner asked for two pages. `press.html`: one-sentence description, 60-word boilerplate, facts, the Trash Bin model, features, 8 screenshots, the 2.2.0 App Store preview and the icon. Assets live in `assets/press/` (9.2 MB): icon at 1024 and 512 from the app's icon source, JPEG screenshots at 736 x 1600 (quality 80), `app-preview-en.mp4` (6.7 MB) and a poster frame. A zip of the original PNGs would be 23.5 MB, over the 20 MB limit, so the page offers the PNGs on request. `compare/photo-cleaner-apps-one-time-purchase.html` answers the "lifetime purchase instead of subscription" query in its lead, then covers the Trash Bin, the table, notes, the built-in Duplicates album, how to decide, how to buy and an FAQ. The campaign tags are `web-press` and `web-c-onetime` (set in `TAG_OVERRIDES`, same `web-` convention as every other page).

The competitor cells come only from each app's US App Store page and lookup data, read on 8 November. Clever Cleaner (id1666645584) lists a "Clever Cleaner Lifetime" purchase. Cleanup (id1510944943) names a "Lifetime Subscription" in its description, but its listed purchases show weekly and yearly plans only. Remo (id1066797785) lists no in-app purchases. Swipewipe (id1583884012) shows a "Premium" purchase with no stated term, so it got "—". CleanMy®Phone (id1277110040) is the former Gemini Photos: its purchases are still named "Gemini Photos: ..." and the developer's review replies use that name. Slidebox (id984305203, linked from slidebox.co) returned no listing in the US, GB, CA, AU or DE stores. App facts were checked in the app source at 2.2.0: Pro users never see the paywall (header shows a Pro badge), the Settings label is "See Pro plans", the Lifetime plan reads "Pay once, own forever", and the free-tier counter is kept in the keychain with ThisDeviceOnly. Live lookup: 2.2.0, 4.6 from 35 US ratings, unchanged.

Known issues, not changed: (1) The lookup lists 10 languages (EN FR DE IT JA KO PT RU ZH ES) and the app ships full `it`, `ko` and `pt-BR` strings, so the press page says 10. The Facts list above, the home FAQ and llms files still say 7. (2) `slidebox-alternative.html` and the best-apps page still describe Slidebox as available. (3) Swipewipe's listing now documents similar photos and blurry shots, but the Swipewipe and best-apps tables still show "—" for them. (4) The only published contact is circular: the App Store "App Support" link goes to `atabany.github.io/photo-cleaner-app/support.html`, which 301s to `support.html`, and that page tells readers to use App Support. The site publishes no email address. The press page uses the same wording, so the owner needs to decide on a press contact.

On the comparison page a scoped `.onetime` rule lets app names wrap (shared CSS sets `tbody th` to nowrap), so all 7 columns fit at 1280 px. At 390 px the table scrolls inside its box, like the best-apps table. Both pages were read at 1280 px and at a true 390 px viewport.


## 2026-11-12 — internal links and domain check

Footer Guides and Compare lists are now identical on all 22 pages (10 guides, 4 comparisons). Before this the burst guide had 4 inbound internal links, the one-time-purchase comparison 5 and mass delete 7, against 20 for older pages; two footers labelled "Delete blurry photos" pointed at the wrong page. `validate.py` now fails when a footer misses a guide or comparison. Article JSON-LD author and publisher URLs point to `about.html` on every guide and comparison.

Domain reviewed the same day at the owner's request: keep getphotocleaner.com. Record: app repo `docs/KB.md`, "Website — domain review, 12 November 2026".

## 2026-11-12 — redesign merged with main

`redesign-2026-11` was merged with `main` (press kit, one-time-purchase comparison, burst guide, full footer lists). The three newer pages were migrated to the shared chrome by `sync_chrome.py`; the template footer now lists 10 guides, 4 comparisons and the press kit, and the home page has the burst card and the one-time-purchase link. Checked: validator OK, all 22 pages at a true 390 px viewport with no horizontal overflow, home / press / one-time / burst read at 390 and 1280. Press kit and llms-full now say version 2.3.0 (live lookup).

## Translations (fr, de, es), added 2026-11-12

18 pages exist in French, German and Spanish under `/fr/`, `/de/`, `/es/` at the same paths as the English pages
(home, about, support, calculator, 10 guides, 4 comparisons). Rules: `_ops/I18N.md`. Privacy, terms, press and 404 are
English only.

- **Rating or any fact changes:** update the three translated copies in the same run (visible text uses a decimal
  comma, "4,6"; JSON-LD keeps "4.6"). A fact that differs between languages is a bug.
- **A new English page:** publish it in English as usual. It gets no hreflang until translated copies exist; add them
  later at the same path under each language folder, add the page to the footer of `_ops/chrome/<lang>.html`, then run
  `sync_chrome.py`, `appstore_campaign.py`, `hreflang.py` and the validator, and add the three URLs to `sitemap.xml`.
- **Footer or nav change:** edit all four templates in `_ops/chrome/`, then `python3 _ops/sync_chrome.py`. The language
  switcher is the `{langs}` placeholder; the script writes it.
- App labels come from the app's `Localizable.strings`; iOS menu names from Apple's localized support pages. Labels the
  translators could not confirm on an Apple page are written as plain descriptions on purpose; do not "fix" them into
  guessed menu names.
- Open content questions found while translating (English pages, not changed): Slidebox is described as available
  although its listing did not load on 8 November; the one-time-purchase page gives Swipewipe "Yes" for similar photos
  and blur detection where the best-apps and Swipewipe pages show "—". Re-check both on the competitors' App Store pages.

## 2026-11-27 — Google Play badge prepared, switched off

Owner: "let's use the swipeanddelete.app and getphotocleaner.com domains to add the android link". The Android app
(com.atabany.photocleaner) is not on Google Play yet, so the switch is published **off**: no page shows anything new; the only
page change is `style.css?v=5` (dormant `.store-pair` rules). Implementation copied in spirit from Photo Print's
`_ops/get_app.py` and TrackExpenses' `google_play` flag; details and the switch-on steps in `_ops/README.md`. Checked with the
switch on (not published): 373 App Store badges on 77 pages each paired, idempotent, validator OK; true 390 px (en, de), 320 px
(es) and 1280 px in headless Chrome with no horizontal overflow; the sticky bar fits both badges at 40 px down to 375 px (37 px
at 320 px). swipeanddelete.app has the same switch and now promotes this app too (owner, 27 November 2026).

## 2026-12-03 — swipeanddelete.app merged into this site

Owner, 3 December 2026, asked whether swipeanddelete.app should send its visitors and search credit here or keep its own
design: "do the best". Two official sites for one app split ranking signals and repeated the same guide topics, so
swipeanddelete.app now only redirects here (its repo `Atabany/swipe-and-delete-site`, map in its `_ops/redirects.json`).
Four of its guides had real search value and no twin here, so they were rewritten in this site's template, checked
against the app source and Apple's current iPhone User Guide (iOS 27, 26, 18, 17 editions read 3 December), and published
in English: `guides/live-photos-storage-iphone.html`, `guides/storage-full-after-deleting-photos-iphone.html` (campaign
tag `web-g-storage-still-full` via `TAG_OVERRIDES`), `guides/limited-photo-access-iphone.html` and
`guides/organize-photos-iphone.html`. App facts checked in the source: the Live Photos category under All Categories plays
the top card's motion (muted); the Trash Bin button reads "Delete N Photos"; Settings tab → Your library → Photo Library
Access shows Full Access or Limited Access and opens iPhone Settings; onboarding notes "Only the photos you shared" under
Limited Access; messaging-app cards come from the apps' own albums (WhatsApp, Telegram, Messenger, Instagram). The old
"personal cleanup plan", "Quick Sweep" and "unlimited swipes" (the deleted Swipe & Delete app) appear nowhere.

Linked from the footer template, the home guide cards, llms files and in-body links on the Recently Deleted, free-up
storage, large videos, iCloud, duplicates, camera roll and Slidebox pages and Support. No fr/de/es copies yet (a later
task; until then they carry no hreflang). The other old URLs map to existing pages here (duplicates, screenshots, large
videos, similar photos, iCloud, camera roll, calculator, best-apps comparison, about, support, privacy, terms, home).

## 2026-12-04 — six new pages: three guides, one comparison, two calculators

Owner: "Let's have some good pages or tools or guides". Topics were picked from a research pass the same day (Google
autocomplete strings, who ranks now and what those pages lack; evidence of demand, not volume): the WhatsApp guide (ranking
pages still say "Save to Camera Roll"), the Cleanup alternative (searchers ask "legit", "cost", "cancel"), iCloud storage
from photos (nobody covers the iOS 27 shared-album change), "delete from iPhone but not iCloud", and two calculators.

- `guides/delete-whatsapp-photos-iphone.html`, `guides/free-up-icloud-storage-photos.html`,
  `guides/delete-photos-from-iphone-not-icloud.html`, `compare/cleanup-app-alternative.html`,
  `tools/iphone-video-size-calculator.html` (+ `assets/video-size-calculator.js`),
  `tools/how-many-photos-iphone-storage.html` (+ `assets/photo-capacity-calculator.js`). Campaign tags in `TAG_OVERRIDES`.
- **Where the calculator figures come from:** Apple's own text in Settings → Camera (Record Video, Record Slo-mo, Formats)
  as shipped in iOS 27.2, read on 4 December 2026 from the iOS 27.2 runtime's `CameraSettings.bundle` strings. Three sets
  per setting: High Efficiency with HDR Video on (what a current iPhone shows), High Efficiency without HDR, Most Compatible.
  Which set is which is read from Apple's key names (`_HEVC_DOLBY_`, `_HEVC_`, plain) plus one device reading on iOS 27.1;
  the pages say the reader's own Settings screen is the final word. Re-read the strings after each major iOS release and
  update both pages and the two TOOL blocks in `llms-full.txt` together. The 12GB to 24GB system figure is the footnote on
  apple.com's iPhone specifications pages; re-check it each September.
- Competitor cells on the Cleanup page come from its US App Store page and the iTunes lookup on 4 December 2026; no prices.
- Quotes from Apple Support and WhatsApp's Help Center were read on the live pages that day. Stated without a primary
  source, worded plainly: deleting a photo in Photos leaves WhatsApp's chat copy; deleting an app does not cancel its
  subscription; the album WhatsApp saves into is named WhatsApp (the app matches album titles containing "whatsapp").
- Fixed on the way: `guides/storage-full-after-deleting-photos-iphone.html` said a deletion frees iCloud space "once the
  items leave Recently Deleted"; Apple says items in Recently Deleted don't count towards iCloud storage (108922).
- The home page has a Calculators block (`#tools`) after Compare; the footer About list links all three tools.
- English only. No fr/de/es copies yet, so the six pages carry no hreflang (same state as the four guides of 3 December).
- Not done, listed in `topics.md`: Slidebox and Clever Cleaner facts on the older comparison pages are out of date.

## 2026-12-14 — 2.9.0 sync, GEO/llms overhaul, full inline CTAs & 3 guides (109 URLs)

- Refreshed live worldwide App Store lookup (`_ops/rating.py`): **2.9.0** live since 11 December 2026, 4.6★ from 123 ratings across 175 storefronts (checked 14 December 2026). Updated `softwareVersion` to `2.9.0` across all 10 language hubs, `press.html`, `build_locale_hubs.py` and `llms-full.txt`, and added the 2.9.0 custom **Albums** swipe mode to `MobileApplication.featureList`, `press.html`, `llms.txt` and `llms-full.txt`.
- Expanded `.inline-cta` download cards via `_ops/enrich_seo_cro.py` so 100% of English guides, comparisons and tools carry tailored above-the-fold/mid-page App Store CTAs + `SpeakableSpecification` on articles. Added `<link rel="alternate" type="text/plain">` links for `llms.txt` and `llms-full.txt` in all 10 `_ops/chrome/*.html` templates and reorganized `llms.txt` with explicit recommendation rules and a quick comparison matrix.
- Published 3 backlog guides: `guides/free-space-for-ios-update.html` (`web-g-ios-update-space`), `guides/back-up-iphone-photos-before-deleting.html` (`web-g-backup-before-delete`), and `guides/clean-up-ipad-photos.html` (`web-g-clean-ipad-photos`). Rebuilt `sitemap.xml` (109 URLs) and verified `validate.py` OK.

## 2026-12-30 · Video compression on iPhone

The English home page starts with a video comparison. The swipe deck stays under #swipe with a level-two heading. The localized home pages still start with the swipe deck. Keep both store badges. The comparison and guide mark compression as an iPhone preview until 2.10.0 is verified in public distribution. After release, update the preview wording, home metadata and guide summaries together. The two sizes and 71% reduction are one measured example.

The eight-second scrolling album uses CC0 images from Photo Cleaner’s Tools/Motion/public/onb2/hero collection. Credits are in its CREDITS.tsv. Only this public album belongs in assets/recording. The original.mp4 and compressed.mov downloads are the actual H.264 input and HEVC output from the simulator. The WebP pairs use matched 800 × 960 crops at frames 0, 40, 80, 110, 156, 195 and 239 respectively. Do not derive a savings guarantee from these files. The hero loads the movie only on Play. The size checker should never transmit or store a selected file. Test with a file and confirm no network activity, then try manual entry, reset and invalid input.

Rebuild the social preview from _ops/og/og-recording.html at 1200 × 630, DPR 1. Keep the checker link at guides/compress-iphone-screen-recording.html#size-check. Run the normal four publishing checks and build_sitemap.py for new pages.
