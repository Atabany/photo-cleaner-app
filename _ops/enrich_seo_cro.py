#!/usr/bin/env python3
"""Enrich every guide, comparison and tool page with:
1. Matching FAQPage JSON-LD extracted verbatim from visible <details> FAQs.
2. WebApplication JSON-LD on every tool page.
3. Clean .inline-cta below calculator results and after opening summaries on top commercial guides.
Idempotent.
"""
import html as htmllib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "_ops"))
from appstore_campaign import tag_for

TOP_GUIDES_INLINE_CTA = {
    "guides/delete-duplicate-photos-iphone.html": (
        "Group duplicates &amp; similar shots automatically",
        "Photo Cleaner marks the sharpest shot and puts extras in a Safe Trash Bin. 100 free deletions."
    ),
    "guides/free-up-iphone-storage-photos.html": (
        "Reclaim gigabytes in minutes with a swipe",
        "Find largest videos, duplicates, blurry photos and screenshots on-device. 100 free deletions."
    ),
    "guides/clean-up-camera-roll-fast.html": (
        "Clean up your camera roll one swipe at a time",
        "Left to delete, right to keep, with a Safe Trash Bin before iOS removes anything. 100 free deletions."
    ),
    "guides/delete-blurry-photos-iphone.html": (
        "Flag blurry and out-of-focus photos automatically",
        "On-device Blur Detection finds shaken shots fast — no uploads, no account. 100 free deletions."
    ),
    "guides/find-large-videos-iphone.html": (
        "Sort your largest 4K videos biggest-first",
        "Swipe through your heaviest clips in Largest Files and recover gigabytes safely. 100 free deletions."
    ),
    "guides/delete-similar-photos-iphone.html": (
        "Keep the best shot, swipe away the rest",
        "Similars / Duplicates groups near-identical takes on-device so you clear clutter fast. 100 free deletions."
    ),
    "guides/delete-whatsapp-photos-iphone.html": (
        "Swipe through saved WhatsApp photos in one place",
        "Photo Cleaner puts WhatsApp and Messenger albums in their own swipe lane. 100 free deletions."
    ),
    "guides/free-up-icloud-storage-photos.html": (
        "Clear clutter to shrink both iPhone &amp; iCloud storage",
        "Remove huge videos, duplicates and blurry shots on-device with a Safe Trash Bin. 100 free deletions."
    ),
    "compare/cleanup-app-alternative.html": (
        "Try Photo Cleaner: Swipe Cleanup",
        "100 deletions free, one time. Subscriptions or a one-time lifetime option. 100% on-device."
    ),
    "compare/best-photo-cleaner-apps-iphone.html": (
        "Try Photo Cleaner: Swipe Cleanup free",
        "Swipe left to delete, right to keep — plus duplicates, blur detection, largest videos and a one-time lifetime option."
    ),
    "compare/photo-cleaner-apps-one-time-purchase.html": (
        "Pay once, own Photo Cleaner Pro forever",
        "100 free deletions to try first, plus a one-time lifetime purchase alongside weekly and yearly plans. Zero ads."
    ),
    "compare/clever-cleaner-alternative.html": (
        "Try swipe cleanup with a Safe Trash Bin",
        "Photo Cleaner adds swipe-by-month Memory Lane, custom Albums swipe, blur detection and iPad support. 100 free deletions."
    ),
    "compare/swipewipe-alternative.html": (
        "Swipe cleanup plus automatic duplicates &amp; blur detection",
        "Keep the month-by-month swipe habit and add Largest Files sorting plus a one-time lifetime option. 100 free deletions."
    ),
    "compare/slidebox-alternative.html": (
        "Reclaim gigabytes fast with on-device cleanup",
        "Swipe through duplicates, blurry shots, screenshots, custom albums and huge 4K videos safely. 100 free deletions."
    ),
    "compare/cleanmyphone-alternative.html": (
        "Private on-device cleanup with a one-time lifetime option",
        "No account, no photo uploads, no ads — with swipe review, blur detection and a Safe Trash Bin. 100 free deletions."
    ),
    "compare/remo-duplicate-photos-remover-alternative.html": (
        "Clean duplicates, similar shots, blur and huge videos in one app",
        "Go beyond exact copies with on-device Similars, Blur Detection and Largest Files. 100 free deletions."
    ),
    "compare/best-duplicate-photo-finder-iphone.html": (
        "Find exact duplicates and near-identical shots on-device",
        "Photo Cleaner marks the sharpest shot and queues the rest in a Safe Trash Bin for review. 100 free deletions."
    ),
    "compare/free-photo-cleaner-apps-iphone.html": (
        "Start with 100 free deletions — no card or trial required",
        "Test swipe cleanup, duplicates, blur detection and largest videos offline on your iPhone. Optional Lifetime Pro."
    ),
    "compare/best-photo-cleaner-apps-android.html": (
        "Cleaning an iPhone or iPad too?",
        "Photo Cleaner: Swipe Cleanup is live on the App Store with 100 free deletions, on-device analysis and a Safe Trash Bin."
    ),
    "guides/delete-screenshots-iphone.html": (
        "Swipe through every screenshot in minutes",
        "Photo Cleaner puts your Screenshots in a fast swipe deck with a Safe Trash Bin before deletion. 100 free deletions."
    ),
    "guides/mass-delete-photos-iphone.html": (
        "Build a safe delete batch one swipe at a time",
        "Swipe left to queue unwanted shots, review your Trash Bin, then confirm once in iOS. 100 free deletions."
    ),
    "guides/recently-deleted-photos-iphone.html": (
        "Add a second safety net before Recently Deleted",
        "Photo Cleaner holds every left swipe in its own Trash Bin until you review and confirm. 100 free deletions."
    ),
    "guides/delete-burst-photos-iphone.html": (
        "Clear burst clutter and keep only the sharpest take",
        "Review Bursts and near-identical shots side by side on-device with a Safe Trash Bin. 100 free deletions."
    ),
    "guides/live-photos-storage-iphone.html": (
        "Swipe through Live Photos with motion preview",
        "Photo Cleaner plays each Live Photo card so you keep real moments and drop accidental clips. 100 free deletions."
    ),
    "guides/storage-full-after-deleting-photos-iphone.html": (
        "Find the biggest space hogs first",
        "Largest Files ranks heavy 4K videos and huge files top-down so every deletion frees real gigabytes. 100 free deletions."
    ),
    "guides/limited-photo-access-iphone.html": (
        "Works with Full Access or Limited Photo Access",
        "Photo Cleaner runs 100% on-device with zero uploads — share your whole library or only chosen albums. 100 free deletions."
    ),
    "guides/organize-photos-iphone.html": (
        "Clean any custom album before you organize",
        "New in 2.9.0: open a trip or event album in Photo Cleaner and swipe away duds one by one. 100 free deletions."
    ),
    "guides/delete-photos-from-iphone-not-icloud.html": (
        "Clear true clutter so both iPhone and iCloud shrink safely",
        "Remove duplicates, screenshots and oversized videos on-device with a Safe Trash Bin. 100 free deletions."
    ),
    "guides/iphone-storage-full-icloud-photos.html": (
        "Reclaim iPhone and iCloud space without losing favorites",
        "Swipe away large videos, blurry shots and similar takes on-device before emptying Recently Deleted. 100 free deletions."
    ),
    "guides/are-iphone-cleaner-apps-safe.html": (
        "100% on-device photo cleanup — test it in Airplane Mode",
        "Photo Cleaner requires no account, uploads zero photos and reviews every deletion in a Safe Trash Bin. 100 free deletions."
    ),
    "guides/optimize-iphone-storage-explained.html": (
        "Delete real clutter alongside Optimize iPhone Storage",
        "Clear huge videos, duplicates and screenshots on-device so iCloud stays below its cap. 100 free deletions."
    ),
    "guides/delete-telegram-photos-iphone.html": (
        "Clean saved Telegram &amp; WhatsApp images in one swipe lane",
        "Photo Cleaner groups messaging-app albums so you drop memes and keep memories safely. 100 free deletions."
    ),
    "guides/heic-vs-jpg-iphone-storage.html": (
        "Spot your heaviest photos and videos regardless of format",
        "Largest Files surfaces oversized files and duplicates on-device so you free gigabytes fast. 100 free deletions."
    ),
    "guides/iphone-system-data-photos-storage.html": (
        "Clear bulky videos and duplicates cleanly before rebooting",
        "Review your heaviest media in Largest Files and confirm once in Photo Cleaner’s Safe Trash Bin. 100 free deletions."
    ),
    "guides/free-space-for-ios-update.html": (
        "Free gigabytes for an iOS update in five minutes",
        "Open Largest Files in Photo Cleaner to clear heavy 4K videos, duplicates and screenshots safely. 100 free deletions."
    ),
    "guides/back-up-iphone-photos-before-deleting.html": (
        "Backed up? Now clear duplicates and blur fast",
        "Swipe left to delete, right to keep, with a Safe Trash Bin before iOS removes anything. 100 free deletions."
    ),
    "guides/clean-up-ipad-photos.html": (
        "Native swipe photo cleanup on iPad and iPhone",
        "Photo Cleaner runs on iPadOS 17+ and iOS 17+ on-device with zero uploads and a Safe Trash Bin. 100 free deletions."
    ),
}

TOOL_CTA_COPY = {
    "en": ("Ready to clear that space on your iPhone?", "Try Photo Cleaner: Swipe Cleanup free (100 deletions, one time). On-device, safe Trash Bin, no account.", "Download Photo Cleaner on the App Store", "Download on the App Store", "app-store-badge.svg", 132),
    "fr": ("Prêt à libérer cet espace sur votre iPhone\u00a0?", "Essayez Photo Cleaner gratuitement (100 suppressions offertes). Sur l’appareil, sans compte.", "Télécharger Photo Cleaner dans l’App Store", "Télécharger dans l’App Store", "app-store-badge-fr.svg", 139),
    "de": ("Bereit, diesen Speicher auf deinem iPhone freizugeben?", "Teste Photo Cleaner kostenlos (100 Löschungen gratis). 100 % auf dem Gerät, kein Konto.", "Photo Cleaner im App Store laden", "Laden im App Store", "app-store-badge-de.svg", 132),
    "es": ("¿Listo para liberar ese espacio en tu iPhone?", "Prueba Photo Cleaner gratis (100 eliminaciones gratuitas). En el dispositivo, sin cuenta.", "Descarga Photo Cleaner en el App Store", "Descargar en el App Store", "app-store-badge-es.svg", 132),
}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = htmllib.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def extract_faqs(html):
    faqs = []
    for m in re.finditer(r"<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>", html, re.S):
        q = strip_tags(m.group(1))
        a = strip_tags(m.group(2))
        if q and a:
            faqs.append((q, a))
    return faqs


def add_to_jsonld(html, rel):
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', html, re.S)
    if not m:
        return html, False
    raw = m.group(2)
    try:
        data = json.loads(raw)
    except Exception:
        return html, False

    if isinstance(data, list):
        graph = data
        data = {"@context": "https://schema.org", "@graph": graph}
    elif "@graph" in data:
        graph = data["@graph"]
    else:
        ctx = data.pop("@context", "https://schema.org")
        graph = [data]
        data = {"@context": ctx, "@graph": graph}

    types = {item.get("@type") for item in graph if isinstance(item, dict)}
    changed = False

    # 1. Add FAQPage if visible <details> FAQs exist and FAQPage is missing
    if ("guides/" in rel or "compare/" in rel or "tools/" in rel) and "FAQPage" not in types:
        faqs = extract_faqs(html)
        if faqs:
            graph.append({
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faqs
                ],
            })
            changed = True

    # 2. Add WebApplication on tool pages if missing
    if "tools/" in rel and "WebApplication" not in types:
        title_m = re.search(r"<title>(.*?)</title>", html, re.S)
        desc_m = re.search(r'<meta name="description" content="([^"]*)"', html)
        canon_m = re.search(r'<link rel="canonical" href="([^"]*)"', html)
        lang_m = re.search(r'<html[^>]*\blang="([^"]+)"', html)
        lang = lang_m.group(1).split("-")[0] if lang_m else "en"
        graph.append({
            "@type": "WebApplication",
            "name": htmllib.unescape(title_m.group(1)).strip() if title_m else "Photo Cleaner Calculator",
            "url": canon_m.group(1) if canon_m else f"https://getphotocleaner.com/{rel}",
            "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "Any (runs locally in your browser)",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "description": htmllib.unescape(desc_m.group(1)).strip() if desc_m else "",
            "inLanguage": lang,
        })
        changed = True

    # 3. Add SpeakableSpecification on Article nodes for AI/voice extraction
    for item in graph:
        if isinstance(item, dict) and item.get("@type") == "Article" and "speakable" not in item:
            item["speakable"] = {
                "@type": "SpeakableSpecification",
                "cssSelector": ["h1", ".lead"],
            }
            changed = True

    if not changed:
        return html, False
    new_json = json.dumps(data, ensure_ascii=False, indent=1)
    return html[:m.start()] + m.group(1) + new_json + m.group(3) + html[m.end():], True


def make_inline_cta(rel, title, sub, lang="en"):
    root = "../" * rel.count("/")
    ct = tag_for(ROOT / rel)
    _, _, aria, badge_alt, badge_file, bw = TOOL_CTA_COPY.get(lang, TOOL_CTA_COPY["en"])
    return (
        f'\n<div class="inline-cta">\n'
        f'  <div class="inline-cta-copy">\n'
        f'    <strong>{title}</strong>\n'
        f'    <span>{sub}</span>\n'
        f'  </div>\n'
        f'  <a class="store-cta" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="{aria}">'
        f'<img class="store-icon" src="{root}assets/apple-touch-icon.png" width="44" height="44" alt="Photo Cleaner app icon">'
        f'<img class="store-badge" src="{root}assets/{badge_file}" width="{bw}" height="44" alt="{badge_alt}"></a>\n'
        f'</div>\n'
    )


def inject_inline_cta(html, rel):
    if 'class="inline-cta"' in html:
        return html, False
    lang_m = re.search(r'<html[^>]*\blang="([^"]+)"', html)
    lang = lang_m.group(1).split("-")[0] if lang_m else "en"

    # Tool pages: right after </form> (below calculator results)
    if "tools/" in rel and "</form>" in html:
        title, sub = TOOL_CTA_COPY.get(lang, TOOL_CTA_COPY["en"])[:2]
        block = make_inline_cta(rel, title, sub, lang)
        idx = html.index("</form>") + len("</form>")
        return html[:idx] + block + html[idx:], True

    # Top commercial English guides & comparisons: right after opening summary / disclosure
    if rel in TOP_GUIDES_INLINE_CTA:
        title, sub = TOP_GUIDES_INLINE_CTA[rel]
        block = make_inline_cta(rel, title, sub, "en")
        # If there's a disclosure note right after lead, place after it; else after <p class="lead">...</p>
        m_note = re.search(r'<p class="note small">.*?</p>', html, re.S)
        if m_note and rel.startswith("compare/"):
            idx = m_note.end()
            return html[:idx] + block + html[idx:], True
        m_lead = re.search(r'<p class="lead">.*?</p>', html, re.S)
        if m_lead:
            idx = m_lead.end()
            return html[:idx] + block + html[idx:], True
    return html, False


def main():
    ld_count = 0
    cta_count = 0
    for p in sorted(ROOT.rglob("*.html")):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("_ops/") or re.match(r"google[0-9a-f]+\.html$", rel) or rel == "404.html":
            continue
        html = p.read_text(encoding="utf-8")
        html, c1 = add_to_jsonld(html, rel)
        html, c2 = inject_inline_cta(html, rel)
        if c1:
            ld_count += 1
        if c2:
            cta_count += 1
        if c1 or c2:
            p.write_text(html, encoding="utf-8")
    print(f"Enriched JSON-LD on {ld_count} page(s), injected .inline-cta on {cta_count} page(s).")


if __name__ == "__main__":
    main()
