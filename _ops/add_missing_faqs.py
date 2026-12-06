#!/usr/bin/env python3
"""Add visible <details> FAQ sections to the 9 older English guides/tool and wire remaining internal links."""
import pathlib
import re

ROOT = pathlib.Path("/Users/mohamedelatabany/indie/photo-cleaner-app-site")

FAQS = {
    "guides/delete-duplicate-photos-iphone.html": [
        ("Does iPhone have a free built-in duplicate photo finder?",
         "Yes. Since iOS 16, Apple Photos includes a Duplicates album under Utilities that merges exact copies and keeps the highest-quality version and metadata."),
        ("Why does Apple Photos not catch similar shots?",
         "Apple's Duplicates album only groups exact or nearly identical copies. Near-duplicate takes of the same scene with slight movement or lighting changes need manual review or an on-device app like Photo Cleaner's Similars / Duplicates finder."),
        ("Can I recover duplicates if I delete the wrong one?",
         "Yes. Deleted photos go to the Recently Deleted album in Apple Photos for 30 days, and in Photo Cleaner swiped items first wait in the in-app Trash Bin before iOS asks you to confirm."),
    ],
    "guides/free-up-iphone-storage-photos.html": [
        ("What frees up the most iPhone photo storage fastest?",
         "Large 4K videos almost always give the fastest win per item, followed by burst extras, duplicate and similar shots, old screenshots and saved WhatsApp media."),
        ("Why did my iPhone storage not drop right after deleting photos?",
         "Deleted photos stay in Recently Deleted for 30 days and still occupy device storage until you empty Recently Deleted in the Photos app."),
        ("Does Optimize iPhone Storage delete my photos?",
         "No. It stores full-resolution originals in iCloud and keeps smaller versions on your iPhone when space is needed. You still need enough iCloud storage for it to sync."),
    ],
    "guides/clean-up-camera-roll-fast.html": [
        ("How fast is swiping through a camera roll compared to selecting in a grid?",
         "Swiping shows one full-screen photo at a time so you decide immediately without squinting at thumbnails or tapping Select repeatedly. Ten minutes a day clears hundreds of photos comfortably."),
        ("What happens if I accidentally swipe left on a photo I want to keep?",
         "In Photo Cleaner, swiping left only moves the photo to the in-app Trash Bin — nothing is deleted immediately. You can tap Undo on the deck or restore any item from the Trash Bin before confirming in iOS."),
        ("Where should I start if I have over 20,000 photos?",
         "Start with the biggest wins: Largest Files (heavy 4K videos), Similars / Duplicates, Screenshots, and Memory Lane month by month so progress feels effortless."),
    ],
    "guides/delete-blurry-photos-iphone.html": [
        ("Does Apple Photos have a built-in blurry photo filter?",
         "No. Apple Photos groups exact duplicates and media types like Screenshots or Videos, but it has no filter for blurry or out-of-focus shots."),
        ("How does Photo Cleaner detect blurry photos?",
         "Photo Cleaner runs on-device sharpness analysis directly on your iPhone or iPad to flag likely out-of-focus or motion-blurred shots, then lets you review them before moving anything to Trash."),
        ("Are my photos uploaded to the cloud for blur detection?",
         "No. Photo Cleaner analyzes every photo 100% on-device with no account, no uploads and no ads, and works offline."),
    ],
    "guides/delete-screenshots-iphone.html": [
        ("How do I find all screenshots on iPhone at once?",
         "Open Apple Photos, scroll down to Media Types, and tap Screenshots. You can tap Select and drag across rows to delete hundreds of screenshots together."),
        ("Do screenshots take up much iPhone storage?",
         "Individual screenshots are usually 0.5 to 3 MB, so a few thousand forgotten receipts, maps and chats easily add up to several gigabytes of clutter."),
        ("Can I delete old screenshots without touching recent ones?",
         "Yes. In Apple Photos scroll to the top of Screenshots for older captures, or use Photo Cleaner to swipe through screenshots by date with a safe Trash Bin."),
    ],
    "guides/find-large-videos-iphone.html": [
        ("Can Apple Photos sort videos by file size?",
         "No. The Videos album in Apple Photos only sorts by date captured or date added. You can check Settings → General → iPhone Storage → Review Large Attachments for some big files, or use Photo Cleaner's Largest Files view to sort every video biggest-first."),
        ("How much space does a 1-minute 4K video take on iPhone?",
         "By Apple's Settings → Camera figures on iOS 27.2, one minute of 4K video takes about 190 MB at 30 fps (High Efficiency) and up to 440 MB at 60 fps."),
        ("How do I get my storage back after deleting big videos?",
         "After deleting videos in Photos or confirming deletion from Photo Cleaner's Trash Bin, empty Photos → Utilities → Recently Deleted so iOS releases the gigabytes immediately."),
    ],
    "guides/iphone-storage-full-icloud-photos.html": [
        ("Why does my iPhone say storage is full when I pay for iCloud+?",
         "iCloud+ adds cloud storage, not physical storage on your iPhone. Make sure Optimize iPhone Storage is turned on under Settings → your name → iCloud → Photos, and clear unneeded large videos and clutter."),
        ("If I delete a photo on my iPhone, does it delete from iCloud too?",
         "Yes, whenever iCloud Photos (Sync this iPhone) is enabled, deletions sync across iCloud and all your signed-in Apple devices."),
        ("Do items in Recently Deleted count toward iCloud storage?",
         "Apple Support notes that photos in Recently Deleted do not count toward your iCloud storage quota, though they still occupy local device storage until emptied or 30 days pass."),
    ],
    "guides/recently-deleted-photos-iphone.html": [
        ("How long do photos stay in Recently Deleted on iPhone?",
         "iOS keeps deleted photos and videos in the Recently Deleted album for 30 days before permanently removing them automatically."),
        ("Can I recover photos after emptying Recently Deleted?",
         "No. Once you tap Delete All inside Recently Deleted and confirm, the deletion is permanent unless you have a separate offline backup on a computer or external drive."),
        ("Does emptying Recently Deleted free up iPhone storage immediately?",
         "Yes. Clearing Recently Deleted releases the local storage held by those photos and videos right away (give Settings → iPhone Storage a moment to recalculate)."),
    ],
    "tools/storage-calculator.html": [
        ("Does this storage calculator scan my iPhone photos?",
         "No. It runs 100% locally in your browser from counts you enter, using decimal GB (1 GB = 1,000 MB). Nothing is sent or stored."),
        ("Why might my real iPhone storage differ from the estimate?",
         "Actual file sizes vary by camera resolution (12 MP, 24 MP or 48 MP), HEIF vs JPEG format, Live Photos, HDR video frame rate, and whether Optimize iPhone Storage is active."),
        ("How do I see my real photo library size on iPhone?",
         "Open Settings → General → iPhone Storage and tap Photos to see exact local space used, or use Photo Cleaner's on-device Storage breakdown to inspect your largest categories."),
    ],
}


def inject_faq(rel, items):
    p = ROOT / rel
    html = p.read_text(encoding="utf-8")
    if "<details>" in html:
        return False
    block = "\n<h2>FAQ</h2>\n" + "\n".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items
    ) + "\n"
    # Insert right before cta-band or </article>
    m = re.search(r'<div class="card cta-band">', html)
    if m:
        html = html[:m.start()] + block + "\n" + html[m.start():]
    else:
        idx = html.rindex("</article>")
        html = html[:idx] + block + "\n" + html[idx:]
    # Bump dateModified if present
    html = re.sub(r'"dateModified":\s*"2026-\d{2}-\d{2}"', '"dateModified": "2026-12-06"', html)
    p.write_text(html, encoding="utf-8")
    return True


def main():
    n = 0
    for rel, items in FAQS.items():
        if inject_faq(rel, items):
            n += 1
            print(f"Added visible FAQ to {rel}")

    # Strengthen internal links for terms.html, organize-photos-iphone.html, delete-whatsapp-photos-iphone.html
    for rel, target_anchor, insertion in [
        ("privacy.html", "</article>", '<p class="small">See also our <a href="terms.html">Terms of Use</a> and <a href="support.html">Support</a> pages.</p>\n'),
        ("support.html", "</article>", '<p class="small">Legal details: <a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Use</a>.</p>\n'),
        ("guides/free-up-iphone-storage-photos.html", "<h2>FAQ</h2>", '<p>Want to tidy albums once the clutter is gone? See <a href="../guides/organize-photos-iphone.html">how to organize photos on iPhone</a> and <a href="../guides/are-iphone-cleaner-apps-safe.html">whether iPhone photo cleaner apps are safe</a>.</p>\n\n'),
        ("guides/storage-full-after-deleting-photos-iphone.html", "<h2>FAQ</h2>", '<p>Also check <a href="../guides/delete-whatsapp-photos-iphone.html">how to delete WhatsApp photos on iPhone</a> and <a href="../guides/optimize-iphone-storage-explained.html">Optimize iPhone Storage explained</a>.</p>\n\n'),
    ]:
        p = ROOT / rel
        h = p.read_text(encoding="utf-8")
        if insertion.strip()[:40] not in h and target_anchor in h:
            h = h.replace(target_anchor, insertion + target_anchor, 1)
            p.write_text(h, encoding="utf-8")
            print(f"Added internal link in {rel}")
    print(f"Done ({n} FAQ blocks added).")


if __name__ == "__main__":
    main()
