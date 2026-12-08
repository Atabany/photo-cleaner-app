#!/usr/bin/env python3
"""The App Store rating shown on getphotocleaner.com: the worldwide one, kept current in one place.

Owner, 1 December 2026: the rating must be "the global number for all users" (123 then; the US storefront alone
had 35). Every App Store storefront is looked up and the counts summed; the average is weighted by each
storefront's count. swipeanddelete.app uses the same method (its _ops/refresh_facts.py).

  python3 _ops/rating.py            # look up every storefront, write _ops/rating.json, update every page
  python3 _ops/rating.py --apply    # update every page from _ops/rating.json without looking anything up
  python3 _ops/rating.py --check    # exit 1 if a page shows another count or average (validate.py runs this)

Where the rating appears (all rewritten by this script):
  - elements with class "r-avg" / "r-count" (home hero and reviews line), formatted per language;
  - the facts list: <dt>Rating|Note|Bewertung|Valoración</dt><dd>…</dd>;
  - the home pages' MobileApplication JSON-LD aggregateRating;
  - llms.txt and llms-full.txt.
Never round the count up, never type it by hand."""
import http.client, json, re, ssl, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

OPS = Path(__file__).resolve().parent
SITE = OPS.parent
STATE = OPS / 'rating.json'
APP_ID = '6746700862'
BUNDLE = 'com.atabany.PhotoCleaner'
# Every storefront the iTunes lookup answers for (list from swipeanddelete.app, checked 1 December 2026).
STOREFRONTS = ('ae af ag ai al am ao ar at au az ba bb be bf bg bh bj bm bn bo br bs bt bw by bz ca cd cg ch ci cl cm cn co '
 'cr cv cy cz de dk dm do dz ec ee eg es fi fj fm fr ga gb gd ge gh gm gn gr gt gw gy hk hn hr hu id ie il in iq is it jm '
 'jo jp ke kg kh kn kr kw ky kz la lb lc lk lr lt lu lv ly ma md me mg mk ml mm mn mo mr ms mt mu mv mw mx my mz na ne ng '
 'ni nl no np nr nz om pa pe pg ph pk pl pt pw py qa ro rs ru rw sa sb sc se sg si sk sl sn sr st sv sz tc td th tj tm tn '
 'to tr tt tw tz ua ug us uy uz vc ve vg vn vu ws xk ye za zm zw').split()

MONTHS = {
 'en': 'January February March April May June July August September October November December'.split(),
}

def lookup(country, ctx):
    last = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(f'https://itunes.apple.com/lookup?id={APP_ID}&country={country}', context=ctx, timeout=30) as r:
                res = json.load(r)['results']
            return res[0] if res else None
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError, json.JSONDecodeError) as e:
            last = e
            time.sleep(0.4 * (attempt + 1))
    raise SystemExit(f'Lookup failed for storefront {country}: {last}; nothing written.')

def refresh():
    try:
        ctx = ssl.create_default_context(cafile='/etc/ssl/cert.pem')
    except Exception:
        ctx = ssl.create_default_context()
    with ThreadPoolExecutor(6) as pool:
        found = [x for x in pool.map(lambda c: lookup(c, ctx), STOREFRONTS) if x]
    if not found or any(x.get('bundleId') != BUNDLE for x in found):
        raise SystemExit('A storefront answered with another app (or none answered); nothing written.')
    count = sum(x.get('userRatingCount', 0) for x in found)
    avg = sum(x.get('userRatingCount', 0) * x.get('averageUserRating', 0) for x in found) / count if count else 0
    old = json.loads(STATE.read_text()) if STATE.exists() else {}
    if old and count < old.get('count', 0):
        print(f"Note: the worldwide count went down ({old['count']} → {count}); Apple resets nothing, so check before publishing.")
    state = {
        'count': count,
        'average': round(avg, 5),
        'storefronts': len(found),
        'us_count': next((x.get('userRatingCount') for x in found if x.get('trackViewUrl', '').count('/us/')), None),
        'version': found[0].get('version'),
        'checked': datetime.now(ZoneInfo('Asia/Dubai')).date().isoformat(),
    }
    STATE.write_text(json.dumps(state, indent=2) + '\n')
    print(f"Worldwide: {count} ratings, average {state['average']} across {len(found)} storefronts (version {state['version']}).")
    return state

def fmt(state):
    avg = f"{round(state['average'], 1):.1f}"
    n = state['count']
    d = datetime.fromisoformat(state['checked'])
    en_n, fr_n, dot_n = f"{n:,}", f"{n:,}".replace(',', '\u202f'), f"{n:,}".replace(',', '.')
    c_avg = avg.replace('.', ',')
    return {
        'en': dict(avg=avg, count=en_n, dd=f"{avg}★ on the App Store, from {en_n} ratings worldwide"),
        'fr': dict(avg=c_avg, count=fr_n, dd=f"{c_avg}★ sur l’App Store, sur la base de {fr_n} notes dans le monde"),
        'de': dict(avg=c_avg, count=dot_n, dd=f"{c_avg}★ im App Store, aus {dot_n} Bewertungen weltweit"),
        'es': dict(avg=c_avg, count=dot_n, dd=f"{c_avg}★ en el App Store, con {dot_n} valoraciones en todo el mundo"),
        'pt': dict(avg=c_avg, count=dot_n, dd=f"{c_avg}★ na App Store, com {dot_n} avaliações no mundo todo"),
        'it': dict(avg=c_avg, count=dot_n, dd=f"{c_avg}★ su App Store, da {dot_n} valutazioni nel mondo"),
        'ja': dict(avg=avg, count=en_n, dd=f"App Store で {avg}★（世界中で {en_n} 件の評価）"),
        'ko': dict(avg=avg, count=en_n, dd=f"App Store 평점 {avg}★ (전 세계 {en_n}개 평가)"),
        'ru': dict(avg=c_avg, count=fr_n, dd=f"{c_avg}★ в App Store по {fr_n} оценкам по всему миру"),
        'ar': dict(avg=avg, count=en_n, dd=f"{avg}★ على App Store من {en_n} تقييماً عالمياً"),
        'llms': f"rated {avg} out of 5 from {en_n} ratings across all App Store countries (checked {d.day} {MONTHS['en'][d.month-1]} {d.year})",
        'llms_full': f"Rating: {avg} out of 5 from {en_n} ratings across all App Store countries (checked {d.day} {MONTHS['en'][d.month-1]} {d.year})",
        'ld_avg': avg, 'ld_count': str(n),
    }

DT = {'en': 'Rating', 'fr': 'Note', 'de': 'Bewertung', 'es': 'Valoración', 'pt': 'Avaliação', 'it': 'Valutazione', 'ja': '評価', 'ko': '평점', 'ru': 'Оценка', 'ar': 'التقييم'}

def lang_of(path):
    rel = path.relative_to(SITE).parts
    return rel[0] if rel[0] in ('fr', 'de', 'es', 'pt', 'it', 'ja', 'ko', 'ru', 'ar') else 'en'

def render(text, lang, f):
    L = f[lang]
    text = re.sub(r'(<[a-z]+ class="r-avg"[^>]*>)[^<]*(</)', lambda m: m.group(1) + L['avg'] + m.group(2), text)
    text = re.sub(r'(<[a-z]+ class="r-count"[^>]*>)[^<]*(</)', lambda m: m.group(1) + L['count'] + m.group(2), text)
    text = re.sub(r'(<dt>' + DT[lang] + r'</dt><dd>)[^<]*(</dd>)', lambda m: m.group(1) + L['dd'] + m.group(2), text)
    text = re.sub(r'("ratingValue": ")[\d.]+(",\s*"ratingCount": ")\d+(")',
                  lambda m: m.group(1) + f['ld_avg'] + m.group(2) + f['ld_count'] + m.group(3), text)
    return text

def pages():
    return sorted(p for p in SITE.rglob('*.html') if '_ops' not in p.parts and not p.name.startswith('google'))

def apply(state, check=False):
    f = fmt(state)
    stale = []
    for p in pages():
        old = p.read_text(encoding='utf-8')
        new = render(old, lang_of(p), f)
        if new != old:
            stale.append(str(p.relative_to(SITE)))
            if not check:
                p.write_text(new, encoding='utf-8')
    for name, key, pat in (('llms.txt', 'llms', r'rated [\d.]+ out of 5 from [\d,]+ ratings[^()]*\(checked [^)]*\)'),
                           ('llms-full.txt', 'llms_full', r'Rating: [\d.]+ out of 5 from [\d,]+ ratings[^()\n]*\(checked [^)]*\)')):
        p = SITE / name
        old = p.read_text(encoding='utf-8')
        if not re.search(pat, old):
            stale.append(f'{name} (rating line not found)')
            continue
        new = re.sub(pat, f[key], old)
        if new != old:
            stale.append(name)
            if not check:
                p.write_text(new, encoding='utf-8')
    return stale

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--check' in args or '--apply' in args:
        if not STATE.exists():
            raise SystemExit('No _ops/rating.json yet: run python3 _ops/rating.py once.')
        state = json.loads(STATE.read_text())
    else:
        state = refresh()
    if '--check' in args:
        stale = apply(state, check=True)
        if stale:
            print('Rating out of date on: ' + ', '.join(stale) + ' (run python3 _ops/rating.py --apply)')
            sys.exit(1)
        print(f"Rating OK: {state['count']} ratings, {state['average']} (checked {state['checked']}).")
    else:
        stale = apply(state)
        print(f"Updated {len(stale)} file(s)." if stale else 'Every page already shows this rating.')
