#!/usr/bin/env python3
"""The home page hero (swipe demo) for en, fr, de and es, written from one template.

Mobile first (owner, 2026-12-01: "mobile first … the first glance is top … catchy and hooky", "we need tons of downloads").
On a phone the first screen shows, in this order: the worldwide rating, the headline, the App Store button and a photo
deck the visitor can swipe like the app (assets/main.js, initDeck). The lead and chips come after the deck on phones and
before the button on wide screens (CSS grid placement). Without JS the top card shows still and the controls stay hidden.

Run after editing STRINGS or TEMPLATE:  python3 _ops/build_hero.py && python3 _ops/rating.py --apply
It also moves the Reviews section right after the hero (social proof early) and keeps the preload on the first card."""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent

# Deck order = top card first. The first card is the hero image (preloaded); the demo keeps it (right) and then
# deletes the receipt (left), so a visitor sees both gestures and the counter move within two seconds. kind: junk cards add their size to "freed" when swiped left (any card can go either way).
CARDS = [
    ('cat', 'photo', 3.1), ('receipt', 'shot', 1.2), ('blurry', 'blur', 2.6), ('lake', 'photo', 4.4),
    ('video', 'video', 412), ('meme', 'shot', 0.9), ('pancakes', 'photo', 2.8), ('ticket', 'shot', 1.4),
]

STRINGS = {
 'en': dict(
  root='', ct='web-home', dec='.', mb='MB', gb='GB',
  rating_tail='ratings on the App Store', sr_stars=' out of 5 stars',
  kicker='Photo Cleaner: Swipe Cleanup', l1='Keep the shot.', l2='Lose the clutter.',
  lead='Free up iPhone storage one swipe at a time. Compare similar photos, find big videos and review every deletion.',
  cta_aria='Download Photo Cleaner on the App Store', icon_alt='Photo Cleaner app icon', badge_alt='Download on the App Store',
  chips_label='At a glance', chips=['100 free deletions', 'No ads', 'No account'],
  deck_label='Try the swipe: a demo with sample photos', hint='Swipe left to delete or right to keep.',
  note='Sample photos and file sizes', del_='Delete', keep='Keep', freed='freed',
  kinds=dict(shot='Screenshot', photo='Photo', blur='Blurry', video='Video'),
  alts=dict(receipt='Sample screenshot: a shop receipt', cat='Sample photo: an orange cat', blurry='Sample blurry photo: a dog',
            lake='Sample photo: a mountain lake', video='Sample 4K video: a waterfall', meme='Sample screenshot: a meme',
            pancakes='Sample photo: pancakes with syrup', ticket='Sample screenshot: a boarding pass'),
  end_h="Your turn.", end_p='Try your own photos. You can always review the Trash Bin before you confirm.',
  again='Start over'),
 'fr': dict(
  root='../', ct='web-fr-home', badge='app-store-badge-fr.svg', badge_w=158, dec=',', mb='Mo', gb='Go',
  rating_tail='notes sur l’App Store', sr_stars=' étoiles sur 5',
  kicker='Photo Cleaner: Swipe Cleanup', l1='Glissez pour', l2='plus d’espace.',
  lead='Doublons, photos floues, captures d’écran, vidéos très lourdes : un geste par photo. Et rien n’est supprimé tant que vous n’avez pas vérifié la Corbeille.',
  cta_aria='Télécharger Photo Cleaner dans l’App Store', icon_alt='Icône de l’app Photo Cleaner', badge_alt='Télécharger dans l’App Store',
  chips_label='En bref', chips=['Téléchargement gratuit', '100 % sur l’appareil', 'Sans compte'],
  deck_label='Essayez le geste : une démo avec des exemples de photos', hint='Essayez : faites glisser la photo à gauche pour la supprimer, à droite pour la conserver.',
  note='Démo avec des exemples de photos et de tailles', del_='Supprimer', keep='Conserver', freed='libérés',
  kinds=dict(shot='Capture d’écran', photo='Photo', blur='Flou', video='Vidéo'),
  alts=dict(receipt='Exemple de capture d’écran : un ticket de caisse', cat='Exemple de photo : un chat roux', blurry='Exemple de photo floue : un chien',
            lake='Exemple de photo : un lac de montagne', video='Exemple de vidéo 4K : une cascade', meme='Exemple de capture d’écran : un mème',
            pancakes='Exemple de photo : des pancakes au sirop', ticket='Exemple de capture d’écran : une carte d’embarquement'),
  end_h='Voilà, c’est aussi simple que ça.', end_p='À vous de jouer avec votre pellicule. Rien n’est supprimé tant que vous n’avez pas vérifié la Corbeille.',
  again='Recommencer'),
 'de': dict(
  root='../', ct='web-de-home', badge='app-store-badge-de.svg', badge_w=150, dec=',', mb='MB', gb='GB',
  rating_tail='Bewertungen im App Store', sr_stars=' von 5 Sternen',
  kicker='Photo Cleaner: Swipe Cleanup', l1='Wischen für', l2='mehr Speicher.',
  lead='Duplikate, unscharfe Fotos, Bildschirmfotos und riesige Videos: ein Wisch pro Foto. Gelöscht wird erst, wenn du den Papierkorb geprüft hast.',
  cta_aria='Photo Cleaner im App Store laden', icon_alt='App-Symbol von Photo Cleaner', badge_alt='Laden im App Store',
  chips_label='Auf einen Blick', chips=['Kostenlos laden', '100 % auf dem Gerät', 'Kein Account'],
  deck_label='Probier das Wischen aus: eine Demo mit Beispielfotos', hint='Probier’s aus: Foto nach links wischen zum Löschen, nach rechts zum Behalten.',
  note='Demo mit Beispielfotos und -größen', del_='Löschen', keep='Behalten', freed='freigegeben',
  kinds=dict(shot='Screenshot', photo='Foto', blur='Unscharf', video='Video'),
  alts=dict(receipt='Beispiel-Screenshot: ein Kassenbon', cat='Beispielfoto: eine rote Katze', blurry='Unscharfes Beispielfoto: ein Hund',
            lake='Beispielfoto: ein Bergsee', video='Beispielvideo in 4K: ein Wasserfall', meme='Beispiel-Screenshot: ein Meme',
            pancakes='Beispielfoto: Pancakes mit Sirup', ticket='Beispiel-Screenshot: eine Bordkarte'),
  end_h='So schnell geht’s.', end_p='Jetzt ist deine Mediathek dran. Gelöscht wird erst, wenn du den Papierkorb geprüft hast.',
  again='Von vorn'),
 'es': dict(
  root='../', ct='web-es-home', badge='app-store-badge-es.svg', badge_w=150, dec=',', mb='MB', gb='GB',
  rating_tail='valoraciones en el App Store', sr_stars=' de 5 estrellas',
  kicker='Photo Cleaner: Swipe Cleanup', l1='Desliza y', l2='libera espacio.',
  lead='Duplicados, fotos borrosas, capturas de pantalla y vídeos enormes: un gesto por foto. Y no se elimina nada hasta que revisas la Papelera.',
  cta_aria='Descarga Photo Cleaner en el App Store', icon_alt='Icono de la app Photo Cleaner', badge_alt='Descargar en el App Store',
  chips_label='De un vistazo', chips=['Descarga gratuita', '100 % en el dispositivo', 'Sin cuenta'],
  deck_label='Prueba el gesto: una demo con fotos de ejemplo', hint='Pruébalo: arrastra la foto a la izquierda para eliminarla y a la derecha para conservarla.',
  note='Demo con fotos y tamaños de ejemplo', del_='Eliminar', keep='Conservar', freed='liberados',
  kinds=dict(shot='Captura de pantalla', photo='Foto', blur='Borrosa', video='Vídeo'),
  alts=dict(receipt='Captura de ejemplo: un recibo de compra', cat='Foto de ejemplo: un gato naranja', blurry='Foto borrosa de ejemplo: un perro',
            lake='Foto de ejemplo: un lago de montaña', video='Vídeo 4K de ejemplo: una cascada', meme='Captura de ejemplo: un meme',
            pancakes='Foto de ejemplo: pancakes con sirope', ticket='Captura de ejemplo: una tarjeta de embarque'),
  end_h='Así de rápido.', end_p='Ahora te toca con tus fotos. No se elimina nada hasta que revisas la Papelera.',
  again='Empezar de nuevo'),
}

TRASH = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16M9.5 7V4.8h5V7M6.5 7l.9 12.2c.1 1 .9 1.8 1.9 1.8h5.4c1 0 1.8-.8 1.9-1.8L17.5 7M10 11v6M14 11v6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HEART = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 20.3s-7.8-4.6-7.8-10.3A4.4 4.4 0 0 1 12 7.3a4.4 4.4 0 0 1 7.8 2.7c0 5.7-7.8 10.3-7.8 10.3z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M3 1.8v8.4L10 6z" fill="currentColor"/></svg>'


def num(v, s):
    return (f'{v:.1f}' if v < 10 else f'{v:.0f}').replace('.', s['dec'])


def size(mb, s):
    return f"{num(mb, s)} {s['mb']}" if mb < 1000 else f"{num(mb / 1000, s)} {s['gb']}"


def store_cta(s, lazy=False):
    extra = ' loading="lazy" decoding="async"' if lazy else ''
    return (f'<a class="store-cta" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={s["ct"]}&amp;mt=8" '
            f'aria-label="{s["cta_aria"]}"><img class="store-icon" src="{s["root"]}assets/app-icon-180.webp" width="56" height="56" '
            f'alt="{s["icon_alt"]}"{extra}><img class="store-badge" src="{s["root"]}assets/{s.get("badge", "app-store-badge.svg")}" width="{s.get("badge_w", 150)}" height="50" '
            f'alt="{s["badge_alt"]}"></a>')


def card(i, name, kind, mb, s):
    r = s['root']
    load = ' fetchpriority="high"' if i == 0 else ' loading="lazy"'
    vid = f'<span class="dvid">{PLAY}1:12</span>' if kind == 'video' else ''
    return (f'      <li class="dcard" data-mb="{mb}">'
            f'<img src="{r}assets/deck/{name}-600.webp" srcset="{r}assets/deck/{name}-360.webp 360w, {r}assets/deck/{name}-600.webp 600w" '
            f'sizes="(min-width: 900px) 340px, 74vw" width="600" height="800"{load} decoding="async" alt="{s["alts"][name]}">'
            f'{vid}<span class="dchip">{s["kinds"][kind]} · <b>{size(mb, s)}</b></span>'
            f'<span class="stamp stamp-del" aria-hidden="true">{TRASH}<span>{s["del_"]}</span></span>'
            f'<span class="stamp stamp-keep" aria-hidden="true">{HEART}<span>{s["keep"]}</span></span></li>')


def nbsp_fr(v):
    """French puts a no-break space before : ; ? ! (the rest of the site does)."""
    if isinstance(v, str):
        return re.sub(r' ([:;?!])', '\u00a0\\1', v)
    if isinstance(v, dict):
        return {k: nbsp_fr(x) for k, x in v.items()}
    if isinstance(v, list):
        return [nbsp_fr(x) for x in v]
    return v


def hero(lang):
    s = STRINGS[lang] if lang != 'fr' else {k: nbsp_fr(v) for k, v in STRINGS[lang].items()}
    # Show a sharp landscape when the guided example hands over.
    order = [0, 1, 3, 2, 4, 5, 6, 7] if lang == 'en' else range(len(CARDS))
    cards = '\n'.join(card(i, *CARDS[n], s) for i, n in enumerate(order))
    chips = ''.join(f'<li>{c}</li>' for c in s['chips'])
    units = f'{s["mb"]}|{s["gb"]}|{s["dec"]}'
    prompt = '<p class="demo-title" hidden>Watch a swipe <span aria-hidden="true">↘</span></p>' if lang == 'en' else ''
    replay = '<button class="demo-replay" type="button" hidden>Replay demo</button>' if lang == 'en' else ''
    return f'''<section class="hero" aria-labelledby="hero-h">
  <div class="hero-copy">
  <a class="rating-pill" href="#reviews"><span class="stars" aria-hidden="true">★<span class="stars-more">★★★★</span></span> <span><strong class="r-avg">4.6</strong><span class="sr-only">{s["sr_stars"]}</span> · <span class="r-count">123</span> {s["rating_tail"]}</span></a>
  <h1 id="hero-h"><span class="kicker">{s["kicker"]}</span> <span class="h1-a">{s["l1"]}</span> <span class="h1-b">{s["l2"]}</span></h1>
  <p class="lead hero-lead">{s["lead"]}</p>
  <div class="hero-cta">
    {store_cta(s)}
  </div>
  <ul class="chips hero-chips" aria-label="{s["chips_label"]}">{chips}</ul>
  </div>
  <div class="deck-area">
    {prompt}<div class="deck" data-deck data-units="{units}" data-freed="{s["freed"]}" role="group" aria-label="{s["deck_label"]}">
      <ul class="deck-cards">
{cards}
      </ul>
      <div class="dend" hidden>
        <p class="dend-n"><strong class="freed-total">0 {s["mb"]}</strong> {s["freed"]}</p>
        <h2 class="dend-h">{s["end_h"]}</h2>
        <p class="dend-p">{s["end_p"]}</p>
        {store_cta(s, lazy=True)}
        <button class="dagain" type="button">{s["again"]}</button>
      </div>
    </div>
    <div class="deck-controls" hidden>
      <button class="dbtn dbtn-del" type="button" aria-label="{s["del_"]}">{TRASH}</button>
      <p class="freed"><strong class="freed-n">0 {s["mb"]}</strong> <span>{s["freed"]}</span></p>
      <span class="sr-only" aria-live="polite" data-live></span>
      <button class="dbtn dbtn-keep" type="button" aria-label="{s["keep"]}">{HEART}</button>
    </div>
    <p class="deck-hint" hidden>{s["hint"]}</p>
    <p class="deck-note">{s["note"]}</p>{replay}
  </div>
</section>'''


def build(lang):
    p = SITE / ('index.html' if lang == 'en' else f'{lang}/index.html')
    t = p.read_text(encoding='utf-8')
    t, n = re.subn(r'<section class="hero".*?\n</section>', lambda m: hero(lang).replace("<h1 ", "<h2 ").replace("</h1>", "</h2>") if lang == "en" else hero(lang), t, count=1, flags=re.S)
    assert n == 1, f'{p}: hero not found'
    # Preserve the English product tour before reviews.
    m = re.search(r'\n<section class="section" id="reviews".*?\n</section>\n', t, flags=re.S)
    if m and lang != "en":
        block = m.group(0)
        t = t[:m.start()] + '\n' + t[m.end():]
        i = t.index('</section>', t.index('<section class="hero"')) + len('</section>')
        t = t[:i] + '\n' + block.rstrip('\n') + t[i:]
    # English preloads the comparison frame. Localized pages start with the swipe deck.
    r = STRINGS[lang]['root']
    t = re.sub(r'<link rel="preload" as="image"[^>]*>', '<link rel="preload" as="image" href="assets/recording/sky-Album.webp" fetchpriority="high">' if lang == 'en' else
               f'<link rel="preload" as="image" href="{r}assets/deck/cat-600.webp" imagesrcset="{r}assets/deck/cat-360.webp 360w, {r}assets/deck/cat-600.webp 600w" imagesizes="(min-width: 900px) 340px, 74vw" fetchpriority="high">', t, count=1)
    # Calm icons: the privacy icons were lavender.
    t = t.replace('stroke="#B094FF"', 'stroke="#FFFFFF"')
    p.write_text(t, encoding='utf-8')
    print('hero written:', p.relative_to(SITE))


if __name__ == '__main__':
    for lang in STRINGS:
        build(lang)
