#!/usr/bin/env python3
"""Bouwt de HTML-pagina's van de site uit gedeelde onderdelen. Draai: python3 build.py"""
import hashlib
import json
import math
import re
from urllib.parse import quote
from pathlib import Path

from src.showlog import SHOWLOG, HIGHLIGHTS, press_for
from src.stories import STORIES
from src.i18n import TR
from src.i18n_en import TR_EN, SEG_EN, RE_EN
from src.i18n_de import SEG_DE, RE_DE
from src.seg import walk

ROOT = Path(__file__).parent
MAIL = 'info@matrixeventsupport.nl'
TEL = '+31630971404'
TEL_TXT = '+31 6 30971404'
INSTA = 'https://www.instagram.com/matrix.eil/'
WHATSAPP = 'https://wa.me/31630971404'
# Eigen domein (zie CNAME)
BASE = 'https://matrixeil.nl/'
CURRENT = 'index.html'
GTF = 'GTF Franzen Sound Light Vision'
LANG = 'nl'
# Vertaalde pagina's: NL-bestand -> (Engels, Duits). De rest van de site blijft Nederlands.
I18N = {'index.html': ('index.html', 'index.html'), 'diensten.html': ('services.html', 'leistungen.html'),
        'projecten.html': ('projects.html', 'projekte.html'), 'operators.html': ('operators.html', 'operators.html'),
        'over.html': ('about.html', 'ueber-uns.html'), 'lichttafel.html': ('lighting-desk.html', 'lichtpult.html'), 'raad-de-show.html': ('guess-the-show.html', 'errate-die-show.html'), 'waarom-matrix.html': ('why-matrix.html', 'warum-matrix.html'), 'soundcheck.html': ('soundcheck.html', 'soundcheck.html'), 'call-time.html': ('call-time.html', 'call-time.html'), 'achter-matrix.html': ('behind-matrix.html', 'hinter-matrix.html')}
LANGS = ('nl', 'en', 'de')
LOCALE = {'nl': 'nl_NL', 'en': 'en_GB', 'de': 'de_DE'}


def has_lang(lang, page):
    """Bestaat deze pagina in deze taal? Sinds december 2026 heeft elke taal de hele site."""
    return True


def lang_name(lang, page):
    """Bestandsnaam van een pagina in de taalmap (bijv. diensten.html -> services.html)."""
    if page in I18N:
        return I18N[page][LANGS.index(lang) - 1]
    return page


def lang_path(lang, page):
    """Pad vanaf de root naar een pagina in een taal (valt terug op de home van die taal)."""
    if lang == 'nl':
        return page
    return f'{lang}/' + (lang_name(lang, page) if has_lang(lang, page) else 'index.html')


def lang_href(lang, page):
    """Link vanaf de huidige pagina naar een pagina in een taal."""
    return ('' if LANG == 'nl' else '../') + lang_path(lang, page)

QUOTES = [
    ('Niemand stapt twee keer in dezelfde rivier.', 'Heraclitus'),
    ('Alles stroomt.', 'Heraclitus'),
    ('De weg omhoog en de weg omlaag zijn één en dezelfde.', 'Heraclitus'),
    ('Karakter is lotsbestemming.', 'Heraclitus'),
    ('De verborgen harmonie is sterker dan de zichtbare.', 'Heraclitus'),
    ('Wie het onverwachte niet verwacht, zal het niet vinden.', 'Heraclitus'),
    ('De zon is elke dag nieuw.', 'Heraclitus'),
    ('Execution is the chariot of genius.', 'William Blake'),
]

FONTS = ('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500'
         '&family=Space+Grotesk:wght@300;400;500;600;700&display=swap')

def ver(path):
    return hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


NAV = [('diensten.html', 'Diensten'), ('projecten.html', 'Projecten'), ('operators.html', 'Operators'), ('over.html', 'Over'), ('argus.html', 'Argus')]
NAV_T = {'en': ['Services', 'Projects', 'Operators', 'About', 'Argus'], 'de': ['Leistungen', 'Projekte', 'Operators', 'Über uns', 'Argus']}
PORTAL = '<div class="portal" aria-hidden="true"><div class="void"></div><div class="ring"></div></div>'


ORG = {
    '@context': 'https://schema.org', '@type': 'ProfessionalService', '@id': BASE + '#matrix',
    'name': 'MATRIX E.I.L.', 'url': BASE, 'logo': BASE + 'assets/img/logo-matrix.png', 'image': BASE + 'assets/img/hero.jpg',
    'description': 'Stage- en lichtontwerp, lichtprogrammering en live operation, VJ en visual content en LED-infrastructuur voor festivals en evenementen.',
    'email': MAIL, 'telephone': TEL, 'areaServed': {'@type': 'Country', 'name': 'Nederland'},
    'sameAs': [INSTA], 'knowsAbout': ['Lichtontwerp', 'Stage design', 'Lichtprogrammering', 'Live operation', 'VJ', 'Visual content', 'LED-schermen'],
}


def crumbs(*items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': BASE + (u if u != 'index.html' else '')} for i, (n, u) in enumerate((('Home', 'index.html'),) + items)]}


def head(title, desc, image='assets/img/hero.jpg', icon='assets/img/favicon.png', ld=None):
    url = BASE + lang_path(LANG, CURRENT).replace('index.html', '')
    ld = ld if ld is not None else [ORG]
    ld_html = ''.join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    alt = ''
    if CURRENT != '404.html':
        alt = ''.join(f'\n<link rel="alternate" hreflang="{l}" href="{BASE}{lang_path(l, CURRENT).replace("index.html", "")}">' for l in LANGS if has_lang(l, CURRENT))
        alt += f'\n<link rel="alternate" hreflang="x-default" href="{BASE}{CURRENT.replace("index.html", "")}">'
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alt}
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="{LOCALE[LANG]}">
<meta property="og:site_name" content="MATRIX E.I.L.">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#050505">
<link rel="icon" href="{icon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/css/style.css?v={ver('assets/css/style.css')}">{ld_html}
</head>'''


def header(current):
    cur = ' aria-current="page"'
    labels = NAV_T.get(LANG, [l for _, l in NAV])
    navcur = 'argus.html' if current.startswith('argus-') else current
    links = ''.join(f'<a href="{href}"{cur if href == navcur else ""}>{label}</a>' for (href, _), label in zip(NAV, labels))
    langs = ''.join(f'<a href="{lang_href(l, current)}" hreflang="{l}" lang="{l}"{" class=on" if l == LANG else ""}>{l.upper()}</a>' for l in LANGS)
    portal_in = '<div class="portal-in" aria-hidden="true"></div>\n' if current.startswith('argus') else ''
    return f'''{portal_in}{PORTAL}
<div class="standby" aria-hidden="true"><div class="sb">Standby<b class="go">GO</b></div></div>
<div class="haze" aria-hidden="true"><i></i><i></i></div>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="MATRIX E.I.L. home"><img src="assets/img/logo-matrix.png" alt="MATRIX E.I.L." width="600" height="179"></a>
    <div class="showbar" aria-hidden="true"><span class="live">Live</span><span class="sep"></span><span class="tc-wrap">TC <span class="tc">00:00:00:00</span></span><span class="sep s2"></span><span class="cue-now"></span></div>
    <button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Hoofdmenu">{links}<a class="nav-cta" href="#contact">Contact</a><span class="lang" aria-label="Taal / Language / Sprache">{langs}</span></nav>
  </div>
</header>'''


def agenda_json():
    """Komende shows als JSON voor 'Vanavond live' (main.js toont een balk op de showdag zelf)."""
    import datetime as _dt
    from src.agenda import AGENDA as _AG
    today = _dt.date.today().isoformat()
    up = [[a[0], a[1] or a[0], a[2], a[3]] for a in _AG if (a[1] or a[0]) >= today]
    if not up:
        return ''
    return '<script type="application/json" id="agenda-data">' + json.dumps(up, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def footer(extra_js=''):
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="eoc">Einde cuelijst · bedankt voor het kijken</div>
    <p class="foot-quote" title="Klik voor een nieuwe quote"><span>{QUOTES[0][0]}</span> <cite>{QUOTES[0][1]}</cite></p>
    <div class="foot-grid">
      <div class="foot-brand">
        <img src="assets/img/logo-matrix.png" alt="MATRIX E.I.L." width="600" height="179" loading="lazy">
        <p>Execution is the chariot of genius.</p>
      </div>
      <div>
        <h4>Diensten</h4>
        <ul>{''.join(f'<li><a href="{d["slug"]}.html">{d["short"]}</a></li>' for d in DIENSTEN)}</ul>
      </div>
      <div>
        <h4>Pagina's</h4>
        <ul><li><a href="waarom-matrix.html">{L3("Waarom MATRIX", "Why MATRIX", "Warum MATRIX")}</a></li><li><a href="projecten.html">Projecten</a></li><li><a href="aftermovies.html">Aftermovies</a></li><li><a href="agenda.html">Agenda</a></li><li><a href="lichttafel.html">{L3("Neem de tafel over", "Take the desk", "Übernimm das Pult")}</a></li><li><a href="raad-de-show.html">{L3("Raad de show", "Guess the show", "Errate die Show")}</a></li><li><a href="over.html">Over</a></li><li><a href="achter-matrix.html">{L3("Achter MATRIX", "Behind MATRIX", "Hinter MATRIX")}</a></li><li><a href="operators.html">Operators</a></li><li><a href="soundcheck.html">Soundcheck</a></li><li><a href="call-time.html">Call time</a></li><li><a href="samenwerking-gtf.html">MATRIX × GTF</a></li><li><a href="aanvraag.html">Aanvraag</a></li><li><a href="voor-festivals.html">Festivals</a></li><li><a href="voor-carnaval.html">Carnaval</a></li><li><a href="voor-verenigingen.html">Verenigingen</a></li><li><a href="faq.html">FAQ</a></li><li><a href="woordenlijst.html">Woordenlijst</a></li><li><a href="argus.html">Argus Systems</a></li><li><a href="argus-roadmap.html">Argus roadmap</a></li></ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul><li><a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="tel:{TEL}">{TEL_TXT}</a></li><li><a href="{INSTA}" target="_blank" rel="noopener">Instagram</a></li></ul>
      </div>
      <div>
        <h4>Fotografie</h4>
        <div class="credits">
          <img src="assets/img/partner-eleven-media.png" alt="Eleven Media" loading="lazy">
          <img src="assets/img/partner-highlite.png" alt="Highlite" loading="lazy">
          <img class="voncken" src="assets/img/partner-voncken.png" alt="Voncken Media Solutions" loading="lazy">
        </div>
      </div>
    </div>
    <div class="foot-bottom">
      <span>&copy; <span data-year>2026</span> MATRIX E.I.L.</span>
      <a href="privacy.html">Privacy</a>
    </div>
  </div>
</footer>
<button class="to-top" aria-label="Terug naar boven"><svg viewBox="0 0 54 54" aria-hidden="true"><circle class="track" cx="27" cy="27" r="25"/><circle class="bar" cx="27" cy="27" r="25"/></svg><span aria-hidden="true">↑</span></button>
{agenda_json()}
<script src="assets/js/main.js?v={ver('assets/js/main.js')}"></script>
<script src="assets/js/contact.js?v={ver('assets/js/contact.js')}" defer></script>{extra_js}
</body>
</html>
'''


def cue_head(q, name, tc=''):
    tc_html = f'<span class="tc">{tc}</span>' if tc else ''
    return f'<div class="cue-head reveal"><span class="q">{q}</span><span class="nm">{name}</span><span class="ln"></span>{tc_html}</div>'


def contact_block(q='Q6'):
    return f'''<section class="contact-block" id="contact" data-cue="{q}" data-cue-name="Contact">
  <div class="wrap">
    {cue_head(q, 'Contact', 'Standby for your call')}
    <div class="cb-grid">
    <div class="reveal">
      <div class="standby-line">Standby</div>
      <h2 class="display">Plan je volgende<br><em>editie met ons.</em></h2>
      <p class="lead contact-lead">Werk je aan een festival of evenement en zoek je één partij voor het complete visuele plaatje? Stuur een app of mail, dan denken we vrijblijvend mee.</p>
      <div class="contact-links">
        <a class="wz-cta" href="aanvraag.html">Stel je aanvraag samen →</a>
        <a class="wa" href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp · {TEL_TXT}</a>
        <a href="mailto:{MAIL}">{MAIL}</a>
        <a class="ig" href="{INSTA}" target="_blank" rel="noopener">Instagram · @matrix.eil</a>
      </div>
    </div>
    {contact_form()}
    </div>
  </div>
</section>'''


from src.places import PLACES, SHOW_PLACE
from src import nl_map


def _years(y):
    """'2024–2026' -> ['2024', '2025', '2026']"""
    parts = [int(x) for x in y.replace('-', '–').split('–') if x.strip().isdigit()]
    return [str(v) for v in range(parts[0], parts[-1] + 1)] if parts else []


LABEL_LEFT = {'schijndel'}  # label links van de stip waar buren overlappen


def show_map(q):
    """Kaart met alle shows uit het showlog waarvan de plaats bekend is (src/places.py)."""
    import html as _h
    by = {}
    for y, show, role, client, slug in SHOWLOG:
        key = next((v for k, v in SHOW_PLACE.items() if show.startswith(k)), None)
        if key:
            by.setdefault(key, []).append({'y': _years(y), 'yl': y, 's': show, 'r': role})
    pts = {k: nl_map.proj(PLACES[k][1], PLACES[k][2]) for k in by}
    xs = [p[0] for p in pts.values()]; ys = [p[1] for p in pts.values()]
    pad = 70
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    w, h = x1 - x0, y1 - y0
    if w / h < 1.1:
        grow = h * 1.1 - w; x0 -= grow / 2; w += grow
    else:
        grow = w / 1.1 - h; y0 -= grow / 2; h += grow
    years = sorted({v for items in by.values() for it in items for v in it['y']})
    south = [k for k in by if PLACES[k][1] < 51.0]
    zx = [pts[k][0] for k in south]; zy = [pts[k][1] for k in south]
    zp = 22
    zx0, zy0, zw, zh = min(zx) - zp, min(zy) - zp, max(zx) - min(zx) + 2 * zp + 40, max(zy) - min(zy) + 2 * zp
    if zw / zh < 1.1:
        g2 = zh * 1.1 - zw; zx0 -= g2 / 2; zw += g2
    else:
        g2 = zw / 1.1 - zh; zy0 -= g2 / 2; zh += g2
    pins = ''
    for k, items in sorted(by.items(), key=lambda kv: -pts[kv[0]][1]):
        x, y = pts[k]
        r = 4 + 2.2 * len(items) ** .5
        data = _h.escape(json.dumps(items, ensure_ascii=False))
        pins += f'''<g class="mp-pin{' cl' if k in south else ''}" data-place="{PLACES[k][0]}" data-shows="{data}" data-x="{x}" data-y="{y}" transform="translate({x},{y})" tabindex="0" role="button" aria-label="{PLACES[k][0]}: {len(items)} shows">
        <circle class="mp-halo" r="{r * 2:.1f}"/><circle class="mp-dot" r="{r:.1f}"/><text x="{-(r + 6) if k in LABEL_LEFT else r + 6:.1f}" y="4"{' text-anchor="end"' if k in LABEL_LEFT else ''}>{PLACES[k][0]}</text></g>'''
    total = sum(len(v) for v in by.values())
    ybtn = ''.join(f'<button type="button" data-y="{y}">{y}</button>' for y in years)
    return f'''<section class="section show-map" data-cue="{q}" data-cue-name="{L3('Op de kaart', 'On the map', 'Auf der Karte')}">
  <div class="wrap">
    {cue_head(q, L3('Op de kaart', 'On the map', 'Auf der Karte'), L3('Waar we draaiden', 'Where we ran shows', 'Wo wir Shows gefahren haben'))}
    <div class="mp-grid">
      <div class="mp-copy reveal">
        <h2 class="title">{L3('Van Gulpen<br><em>tot Delft.</em>', 'From Gulpen<br><em>to Delft.</em>', 'Von Gulpen<br><em>bis Delft.</em>')}</h2>
        <p class="lead">{L3('Elke stip is een plek waar we achter de tafel stonden. Klik op een stip, of druk op GO en loop de jaren door.', 'Every dot is a place where we stood behind the desk. Click a dot, or press GO and run through the years.', 'Jeder Punkt ist ein Ort, an dem wir am Pult standen. Klick auf einen Punkt oder drück GO und geh die Jahre durch.')}</p>
        <div class="mp-years" role="group" aria-label="{L3('Jaar', 'Year', 'Jahr')}"><button type="button" class="on" data-y="">{L3('Alles', 'All', 'Alle')}</button>{ybtn}<button type="button" class="mp-go">GO</button></div>
        <div class="mp-info" aria-live="polite"><p class="mp-hint">{L3(f'{total} shows op {len(by)} plekken. Kies een stip.', f'{total} shows in {len(by)} places. Pick a dot.', f'{total} Shows an {len(by)} Orten. Wähl einen Punkt.')}</p></div>
      </div>
      <div class="mp-map reveal">
        <button type="button" class="mp-zoom">{L3('Zoom op Zuid-Limburg', 'Zoom into South Limburg', 'Auf Süd-Limburg zoomen')}</button>
        <svg viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" data-full="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" data-zoom="{zx0:.0f} {zy0:.0f} {zw:.0f} {zh:.0f}" role="group" aria-label="{L3('Kaart met de plekken waar MATRIX shows draaide', 'Map of places where MATRIX ran shows', 'Karte der Orte, an denen MATRIX Shows gefahren hat')}">
          <defs><pattern id="mp-dots" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r=".9" fill="rgba(239,233,223,.16)"/></pattern></defs>
          <path class="mp-land mp-de" d="{nl_map.DE}"/><path class="mp-land mp-be" d="{nl_map.BE}"/>
          <path class="mp-land mp-nl" d="{nl_map.NL}"/><path class="mp-nl-dots" d="{nl_map.NL}" fill="url(#mp-dots)"/>
          {pins}
        </svg>
      </div>
    </div>
  </div>
</section>'''


DESK_PAGE = 'lichttafel.html'
QUIZ_PAGE = 'raad-de-show.html'


def quiz_page():
    """Raad de show: een foto, langzaam onthuld door een volgspot, en vier namen."""
    import html as _h
    data = []
    for slug, t, meta, role, client, single in PROJECTS:
        if slug not in SETS or len(SETS[slug]) < 3:
            continue
        data.append({'t': _h.unescape(t), 'href': f'project-{slug}.html', 'role': _h.unescape(role),
                     'ph': [f'assets/img/proj/{slug}/{f}' for f, _, _ in SETS[slug]]})
    blob = _h.escape(json.dumps(data, ensure_ascii=False))
    title = L3('Raad de show | MATRIX E.I.L.', 'Guess the show | MATRIX E.I.L.', 'Errate die Show | MATRIX E.I.L.')
    desc = L3('Een volgspot onthult langzaam een foto van een van onze shows. Hoe sneller je hem raadt, hoe meer punten. Tien rondes.',
              'A followspot slowly reveals a photo from one of our shows. The faster you guess, the more points. Ten rounds.',
              'Ein Verfolger enthüllt langsam ein Foto einer unserer Shows. Je schneller du sie errätst, desto mehr Punkte. Zehn Runden.')
    return f'''{head(title, desc, 'assets/img/proj/snakepit/cover.jpg')}
<body class="quiz-page">
{header(QUIZ_PAGE)}
<main>
<section class="section page-top qz" data-cue="Q1" data-cue-name="{L3('Raad de show', 'Guess the show', 'Errate die Show')}" data-quiz="{blob}">
  <div class="wrap">
    {cue_head('Q1', L3('Raad de show', 'Guess the show', 'Errate die Show'), L3('10 rondes', '10 rounds', '10 Runden'))}
    <div class="intro-line">
      <h1 class="title reveal">{L3('Raad<br><em>de show.</em>', 'Guess<br><em>the show.</em>', 'Errate<br><em>die Show.</em>')}</h1>
      <p class="lead reveal">{L3('De volgspot onthult langzaam een foto van een van onze shows. Hoe eerder je het goede antwoord kiest, hoe meer punten.',
                                 'The followspot slowly reveals a photo from one of our shows. The sooner you pick the right answer, the more points.',
                                 'Der Verfolger enthüllt langsam ein Foto einer unserer Shows. Je früher du die richtige Antwort wählst, desto mehr Punkte.')}</p>
    </div>
    <div class="qz-game reveal">
      <div class="qz-bar"><span class="qz-round">{L3('Ronde', 'Round', 'Runde')} <b>1</b> / 10</span><span class="qz-pts"><b>100</b> {L3('punten', 'points', 'Punkte')}</span><span class="qz-score">{L3('Score', 'Score', 'Punkte')} <b>0</b></span></div>
      <div class="qz-stage"><img class="qz-img" alt=""><div class="qz-spot"></div>
        <div class="qz-start"><button type="button" class="btn fill qz-go">GO</button><p>{L3('Klaar? Druk op GO.', 'Ready? Press GO.', 'Bereit? Drück GO.')}</p></div>
        <div class="qz-end" hidden><p class="qz-rank"></p><h2 class="qz-final"></h2><p class="qz-line"></p>
          <div class="btns"><button type="button" class="btn fill qz-again">{L3('Nog een keer', 'Play again', 'Nochmal')}</button><button type="button" class="btn qz-share">{L3('Deel je score', 'Share your score', 'Score teilen')}</button></div></div>
      </div>
      <div class="qz-opts"></div>
      <p class="qz-result" aria-live="polite"></p>
    </div>
  </div>
</section>
</main>
{footer(chr(10) + '<script src="assets/js/quiz.js?v=' + ver('assets/js/quiz.js') + '"></script>')}'''


WHY_PAGE = 'waarom-matrix.html'


def why_page():
    """Waarom MATRIX: een crossfader van 'zoals het vaak gaat' (A) naar 'zoals wij het doen' (B), met bewijs per punt."""
    shows = len(SHOWLOG)
    places = len({v for y, s, r, c, sl in SHOWLOG for k, v in SHOW_PLACE.items() if s.startswith(k)})
    tools = len(ARGUS_TOOLS)
    rows = [
        (L3('Eén partij', 'One partner', 'Ein Partner'),
         L3('Licht van de een, LED van de ander, video van een derde. En jij mag het op elkaar laten aansluiten.',
            'Lighting from one company, LED from another, video from a third. And you get to make it all fit together.',
            'Licht von dem einen, LED vom anderen, Video von einem dritten. Und du darfst alles aufeinander abstimmen.'),
         L3('Stage- en lichtontwerp, programmering, visuals en LED uit één hand. Eén ontwerp, één aanspreekpunt.',
            'Stage and lighting design, programming, visuals and LED from one source. One design, one point of contact.',
            'Bühnen- und Lichtdesign, Programmierung, Visuals und LED aus einer Hand. Ein Design, ein Ansprechpartner.'),
         L3('4 disciplines', '4 disciplines', '4 Disziplinen'), 'diensten.html'),
        (L3('Voorbereid', 'Prepared', 'Vorbereitet'),
         L3('De show wordt op de dag zelf in elkaar gezet, terwijl de klok tikt.',
            'The show is put together on the day itself, while the clock is ticking.',
            'Die Show wird am Tag selbst zusammengebaut, während die Uhr tickt.'),
         L3('Waar het kan bouwen we de show vooraf in 3D op en programmeren we hem. Op locatie draait het om focus en details.',
            'Where possible, we build and program the show in 3D in advance. On site it is all about focus and details.',
            'Wo es geht, bauen und programmieren wir die Show vorab in 3D. Vor Ort geht es um Fokus und Details.'),
         L3('Showfile vooraf in Capture', 'Showfile ready in Capture', 'Showfile vorab in Capture'), 'operators.html'),
        (L3('Eigen software', 'Own software', 'Eigene Software'),
         L3('Werken met wat er te koop is, ook als het niet past.',
            'Working with whatever is for sale, even when it does not fit.',
            'Mit dem arbeiten, was es zu kaufen gibt, auch wenn es nicht passt.'),
         L3(f'Wat niet bestaat, bouwen we zelf. ARGUS Systems telt {tools} tools, getest op echte shows. METRON draaide op Ohm Herfstfestival stabiel via de CDJ’s en stuurde het tempo naar grandMA3 en Resolume.',
            f'What does not exist, we build ourselves. ARGUS Systems counts {tools} tools, tested at real shows. At Ohm Herfstfestival, METRON ran stable via the CDJs and sent the tempo to grandMA3 and Resolume.',
            f'Was es nicht gibt, bauen wir selbst. ARGUS Systems umfasst {tools} Tools, getestet auf echten Shows. Auf dem Ohm Herfstfestival lief METRON stabil über die CDJs und schickte das Tempo an grandMA3 und Resolume.'),
         L3(f'{tools} ARGUS-tools', f'{tools} ARGUS tools', f'{tools} ARGUS-Tools'), 'argus.html'),
        (L3('Ontwerp met een reden', 'Design with a reason', 'Design mit Grund'),
         L3('Een vertrouwde opstelling, elke keer weer dezelfde.',
            'A familiar setup, the same one every time.',
            'Ein vertrautes Setup, jedes Mal dasselbe.'),
         L3('Elk ontwerp begint bij de vraag: waarom past dit hier? De plek, het publiek en de aanleiding bepalen het ontwerp. Niet andersom.',
            'Every design starts with the question: why does this fit here? The venue, the audience and the occasion shape the design. Not the other way round.',
            'Jedes Design beginnt mit der Frage: Warum passt das hier? Ort, Publikum und Anlass bestimmen das Design. Nicht umgekehrt.'),
         L3('Lees de rider', 'Read the rider', 'Lies den Rider'), 'over.html'),
        (L3('Op elke schaal', 'At every scale', 'In jeder Größe'),
         L3('Ervaring met één soort feest, en verder hopen dat het goed gaat.',
            'Experience with one kind of party, and hoping for the best beyond that.',
            'Erfahrung mit einer Art von Fest, und sonst hoffen, dass es gut geht.'),
         L3(f'Van dorpsfeest tot Pinkpop, van carnaval tot Snakepit: {shows} producties op {places} plekken in Nederland en Duitsland.',
            f'From village fête to Pinkpop, from carnival to Snakepit: {shows} productions in {places} places in the Netherlands and Germany.',
            f'Vom Dorffest bis Pinkpop, vom Karneval bis Snakepit: {shows} Produktionen an {places} Orten in den Niederlanden und Deutschland.'),
         L3(f'{shows} producties', f'{shows} productions', f'{shows} Produktionen'), 'projecten.html#showlog'),
    ]
    items = ''.join(f'''
      <li class="wx-row reveal"><span class="wx-n">{i + 1:02d}</span><h3>{t}</h3>
        <div class="wx-ab"><p class="wx-a">{a}</p><p class="wx-b">{b}</p></div>
        <a class="wx-proof" href="{href}">{proof} →</a></li>''' for i, (t, a, b, proof, href) in enumerate(rows))
    stats = [(shows, L3('producties sinds 2022', 'productions since 2022', 'Produktionen seit 2022')),
             (places, L3('plekken op de kaart', 'places on the map', 'Orte auf der Karte')),
             (tools, L3('eigen software-tools', 'in-house software tools', 'eigene Software-Tools')),
             (4, L3('disciplines uit één hand', 'disciplines from one source', 'Disziplinen aus einer Hand'))]
    st = ''.join(f'<div class="wx-stat reveal"><b data-to="{n}">0</b><span>{l}</span></div>' for n, l in stats)
    title = L3('Waarom MATRIX E.I.L. | Licht, video en LED uit één hand', 'Why MATRIX E.I.L. | Lighting, video and LED from one source', 'Warum MATRIX E.I.L. | Licht, Video und LED aus einer Hand')
    desc = L3('Wat MATRIX E.I.L. anders maakt: het hele visuele plaatje uit één hand, voorbereid in 3D, met eigen software van ARGUS Systems en ervaring van dorpsfeest tot Pinkpop.',
              'What sets MATRIX E.I.L. apart: the full visual picture from one source, prepared in 3D, with in-house software from ARGUS Systems and experience from village fête to Pinkpop.',
              'Was MATRIX E.I.L. anders macht: das ganze visuelle Bild aus einer Hand, in 3D vorbereitet, mit eigener Software von ARGUS Systems und Erfahrung vom Dorffest bis Pinkpop.')
    return f'''{head(title, desc, 'assets/img/proj/snakepit/cover.jpg', ld=[ORG, crumbs((L3('Waarom MATRIX', 'Why MATRIX', 'Warum MATRIX'), WHY_PAGE))])}
<body class="page-svc why-page">
{header(WHY_PAGE)}
<main>
<section class="section page-top wx" data-cue="Q1" data-cue-name="{L3('Waarom MATRIX', 'Why MATRIX', 'Warum MATRIX')}">
  <div class="wrap">
    {cue_head('Q1', L3('Waarom MATRIX', 'Why MATRIX', 'Warum MATRIX'), 'A / B')}
    <div class="intro-line">
      <h1 class="title reveal">{L3('Niet nog<br><em>een lichtbedrijf.</em>', 'Not another<br><em>lighting company.</em>', 'Nicht noch<br><em>eine Lichtfirma.</em>')}</h1>
      <p class="lead reveal">{L3('Schuif de crossfader van A naar B. A is hoe het vaak gaat. B is hoe wij het doen.',
                                 'Slide the crossfader from A to B. A is how it often goes. B is how we do it.',
                                 'Schieb den Crossfader von A nach B. A ist, wie es oft läuft. B ist, wie wir es machen.')}</p>
    </div>
    <div class="wx-xf reveal" role="group" aria-label="Crossfader">
      <span class="wx-lab a">A · {L3('Gangbaar', 'Usual', 'Üblich')}</span>
      <input class="wx-fader" type="range" min="0" max="100" value="0" aria-label="{L3('Van gangbaar naar MATRIX', 'From usual to MATRIX', 'Von üblich zu MATRIX')}">
      <span class="wx-lab b">B · MATRIX</span>
    </div>
    <ol class="wx-list">{items}</ol>
  </div>
</section>
<section class="section wx-stats-sec" data-cue="Q2" data-cue-name="{L3('In cijfers', 'In numbers', 'In Zahlen')}">
  <div class="wrap">
    {cue_head('Q2', L3('In cijfers', 'In numbers', 'In Zahlen'), '2022–2026')}
    <div class="wx-stats">{st}</div>
  </div>
</section>
{contact_block('Q3')}
</main>
{footer(chr(10) + '<script src="assets/js/why.js?v=' + ver('assets/js/why.js') + '"></script>')}'''


SC_PAGE = 'soundcheck.html'


def soundcheck_page():
    """Soundcheck: situaties van de vloer. Hoe meer je antwoorden bij onze werkwijze passen, hoe meer je golf in fase komt met die van MATRIX."""
    import html as _h
    Q = [
        (L3('Vijf minuten voor de headliner valt je DMX-lijn weg.', 'Five minutes before the headliner, your DMX line drops out.', 'Fünf Minuten vor dem Headliner fällt deine DMX-Leitung aus.'),
         [(L3('Paniek. Alles herstarten.', 'Panic. Restart everything.', 'Panik. Alles neu starten.'), 0),
          (L3('Rustig naar de reservelijn en de productie kort inlichten.', 'Calmly switch to the backup line and brief the production.', 'Ruhig auf die Reserveleitung und kurz die Produktion informieren.'), 3),
          (L3('Wachten tot de techniek het oplost.', 'Wait for the tech crew to sort it out.', 'Warten, bis die Technik es löst.'), 1)]),
        (L3('Je krijgt een rigplot dat precies lijkt op die van de vorige drie feesten.', 'You get a rig plot that looks exactly like the last three parties.', 'Du bekommst einen Rigplot, der genau wie die letzten drei Feste aussieht.'),
         [(L3('Kopiëren. Scheelt tijd.', 'Copy it. Saves time.', 'Kopieren. Spart Zeit.'), 1),
          (L3('Eerst kijken of het bij deze plek en dit publiek past.', 'First check whether it fits this venue and this crowd.', 'Erst prüfen, ob es zu diesem Ort und diesem Publikum passt.'), 3),
          (L3('Er nog meer fixtures bij zetten.', 'Add even more fixtures.', 'Noch mehr Scheinwerfer dazu.'), 0)]),
        (L3('De showfile.', 'The showfile.', 'Das Showfile.'),
         [(L3('Op de dag zelf programmeren, dan voel je de sfeer.', 'Program it on the day, so you feel the vibe.', 'Am Tag selbst programmieren, dann spürst du die Stimmung.'), 0),
          (L3('Vooraf in 3D voorbereiden en op locatie alleen nog focussen.', 'Prepare it in 3D beforehand and only focus on site.', 'Vorab in 3D vorbereiten und vor Ort nur noch fokussieren.'), 3),
          (L3('Eén standaardfile voor alles.', 'One standard file for everything.', 'Ein Standardfile für alles.'), 1)]),
        (L3('De artiest wil tijdens de set iets anders dan afgesproken.', 'The artist wants something different from what was agreed, mid-set.', 'Der Artist will mitten im Set etwas anderes als abgesprochen.'),
         [(L3('Nee. Zo staat het niet in de rider.', 'No. That is not what the rider says.', 'Nein. So steht es nicht im Rider.'), 0),
          (L3('Kijken wat kan, in overleg en zonder de show in gevaar te brengen.', 'See what is possible, in consultation and without putting the show at risk.', 'Schauen, was geht, in Absprache und ohne die Show zu gefährden.'), 3),
          (L3('Gewoon doen wat hij wil.', 'Just do whatever they want.', 'Einfach machen, was er will.'), 1)]),
        (L3('Een collega heeft een heel ander idee over het ontwerp.', 'A colleague has a completely different idea about the design.', 'Ein Kollege hat eine ganz andere Idee zum Design.'),
         [(L3('Mijn ontwerp. Klaar.', 'My design. Done.', 'Mein Design. Fertig.'), 0),
          (L3('Het gesprek aangaan. Een andere vraag brengt het ontwerp vaak verder.', 'Have the conversation. A different question often takes the design further.', 'Das Gespräch suchen. Eine andere Frage bringt das Design oft weiter.'), 3),
          (L3('Zijn idee overnemen om gedoe te voorkomen.', 'Take their idea to avoid hassle.', 'Seine Idee übernehmen, um Stress zu vermeiden.'), 1)]),
        (L3('Duisternis.', 'Darkness.', 'Dunkelheit.'),
         [(L3('Zo weinig mogelijk. Het publiek wil licht.', 'As little as possible. The crowd wants light.', 'So wenig wie möglich. Das Publikum will Licht.'), 0),
          (L3('Onderdeel van de show. Donker geeft de volgende beweging betekenis.', 'Part of the show. Darkness gives the next move its meaning.', 'Teil der Show. Dunkelheit gibt der nächsten Bewegung Bedeutung.'), 3),
          (L3('Alleen tussen de acts.', 'Only between acts.', 'Nur zwischen den Acts.'), 1)]),
        (L3('De drop komt.', 'The drop is coming.', 'Der Drop kommt.'),
         [(L3('Elke keer alles aan: strobe en blinders.', 'Everything on, every time: strobes and blinders.', 'Jedes Mal alles an: Strobe und Blinder.'), 1),
          (L3('Opbouwen naar het moment en het grote effect bewaren voor wanneer het telt.', 'Build towards the moment and save the big effect for when it counts.', 'Auf den Moment hinarbeiten und den großen Effekt für den richtigen Moment aufheben.'), 3),
          (L3('Niks doen.', 'Do nothing.', 'Nichts tun.'), 0)]),
        (L3('Drie uur ’s nachts. De show is klaar.', 'Three in the morning. The show is over.', 'Drei Uhr nachts. Die Show ist vorbei.'),
         [(L3('Laptop dicht en naar huis.', 'Close the laptop and go home.', 'Laptop zu und nach Hause.'), 1),
          (L3('Showfile opslaan, back-up maken en kort nagaan wat beter kan.', 'Save the showfile, make a backup and briefly review what could be better.', 'Showfile speichern, Backup machen und kurz überlegen, was besser geht.'), 3),
          (L3('De rest laten afbreken.', 'Let the others strike the stage.', 'Die anderen abbauen lassen.'), 0)]),
        (L3('Wat neem je mee, behalve je laptop?', 'What do you bring, apart from your laptop?', 'Was nimmst du mit, außer deinem Laptop?'),
         [(L3('Niks.', 'Nothing.', 'Nichts.'), 0),
          (L3('Reservekabels, een back-up van de showfile en iets te eten.', 'Spare cables, a backup of the showfile and something to eat.', 'Ersatzkabel, ein Backup vom Showfile und etwas zu essen.'), 3),
          (L3('Een goed humeur. Dat is genoeg.', 'A good mood. That is enough.', 'Gute Laune. Das reicht.'), 1)]),
    ]
    blob = _h.escape(json.dumps([{'q': q, 'a': [{'t': t, 'p': p} for t, p in a]} for q, a in Q], ensure_ascii=False))
    res = _h.escape(json.dumps({
        'top': [L3('Op één lijn', 'In phase', 'In Phase'), L3('Je golf ligt over de onze. Zo werken wij ook. Sta jij achter de tafel als operator, programmeur of VJ? Laat van je horen.',
                'Your wave sits right on ours. That is how we work too. Are you behind the desk as an operator, programmer or VJ? Get in touch.',
                'Deine Welle liegt auf unserer. So arbeiten wir auch. Stehst du als Operator, Programmierer oder VJ am Pult? Melde dich.')],
        'mid': [L3('Bijna in sync', 'Almost in sync', 'Fast synchron'), L3('Dichtbij. Een paar keuzes maken we anders, en daar praten we graag over.',
                'Close. We would make a few choices differently, and we are happy to talk about them.',
                'Nah dran. Ein paar Entscheidungen treffen wir anders, und darüber reden wir gern.')],
        'low': [L3('Andere frequentie', 'Different frequency', 'Andere Frequenz'), L3('Onze golven lopen nog uit elkaar. Lees hoe wij werken, en doe de soundcheck daarna nog eens.',
                'Our waves are still out of phase. Read how we work, then run the soundcheck again.',
                'Unsere Wellen laufen noch auseinander. Lies, wie wir arbeiten, und mach den Soundcheck danach noch einmal.')],
    }, ensure_ascii=False))
    mail_subj = quote(L3('Soundcheck: op één lijn', 'Soundcheck: in phase', 'Soundcheck: in Phase'))
    title = L3('Soundcheck: zitten we op één lijn? | MATRIX E.I.L.', 'Soundcheck: are we in phase? | MATRIX E.I.L.', 'Soundcheck: sind wir in Phase? | MATRIX E.I.L.')
    desc = L3('Negen situaties van de vloer. Kies wat jij zou doen en zie of jouw golf in fase komt met die van MATRIX E.I.L. Voor operators, programmeurs en VJ’s.',
              'Nine situations from the floor. Pick what you would do and see whether your wave comes into phase with MATRIX E.I.L. For operators, programmers and VJs.',
              'Neun Situationen aus der Praxis. Wähle, was du tun würdest, und sieh, ob deine Welle mit MATRIX E.I.L. in Phase kommt. Für Operator, Programmierer und VJs.')
    return f'''{head(title, desc)}
<body class="page-svc sc-page">
{header(SC_PAGE)}
<main>
<section class="section page-top sc" data-cue="Q1" data-cue-name="Soundcheck" data-q="{blob}" data-res="{res}">
  <div class="wrap">
    {cue_head('Q1', 'Soundcheck', L3('Voor crew', 'For crew', 'Für Crew'))}
    <div class="intro-line">
      <h1 class="title reveal">{L3('Zitten we<br><em>op één lijn?</em>', 'Are we<br><em>in phase?</em>', 'Sind wir<br><em>in Phase?</em>')}</h1>
      <p class="lead reveal">{L3('Negen situaties van de vloer. Kies wat jij zou doen. Hoe meer je keuzes bij onze werkwijze passen, hoe meer jouw golf in fase komt met die van ons.',
                                 'Nine situations from the floor. Pick what you would do. The more your choices match the way we work, the more your wave comes into phase with ours.',
                                 'Neun Situationen aus der Praxis. Wähle, was du tun würdest. Je mehr deine Entscheidungen zu unserer Arbeitsweise passen, desto mehr kommt deine Welle mit unserer in Phase.')}</p>
    </div>
    <div class="sc-box reveal">
      <div class="sc-scope"><canvas class="sc-wave" aria-hidden="true"></canvas>
        <div class="sc-legend"><span class="m">MATRIX</span><span class="y">{L3('Jij', 'You', 'Du')}</span><span class="sc-phase">{L3('Fase', 'Phase', 'Phase')} <b>—</b></span></div></div>
      <div class="sc-body">
        <div class="sc-intro"><button type="button" class="btn fill sc-go">{L3('Start de soundcheck', 'Start the soundcheck', 'Soundcheck starten')}</button><p>{L3('Twee minuten. Geen goede of foute mensen, wel keuzes.', 'Two minutes. No right or wrong people, just choices.', 'Zwei Minuten. Keine richtigen oder falschen Menschen, nur Entscheidungen.')}</p></div>
        <div class="sc-q" hidden><p class="sc-n"><span>CH</span> <b>01</b> / {len(Q):02d}</p><h2 class="sc-text"></h2><div class="sc-opts"></div></div>
        <div class="sc-end" hidden><p class="sc-rank"></p><h2 class="sc-pct"></h2><p class="sc-line"></p>
          <div class="btns sc-top-btns"><a class="btn fill" href="mailto:{MAIL}?subject={mail_subj}">{L3('Meld je aan', 'Get in touch', 'Melde dich')}</a><a class="btn" href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></div>
          <div class="btns"><a class="btn sc-read" href="over.html">{L3('Lees hoe wij werken', 'Read how we work', 'Lies, wie wir arbeiten')}</a><button type="button" class="btn sc-again">{L3('Nog een keer', 'Again', 'Nochmal')}</button><button type="button" class="btn sc-share">{L3('Deel je uitslag', 'Share your result', 'Ergebnis teilen')}</button></div></div>
      </div>
    </div>
  </div>
</section>
</main>
{footer(chr(10) + '<script src="assets/js/soundcheck.js?v=' + ver('assets/js/soundcheck.js') + '"></script>')}'''


CT_PAGE = 'call-time.html'


def calltime_page():
    """Call time: een hele showdag in twaalf momenten. Elke keuze telt voor een rol; aan het eind je rol en je eigen dag als cuelijst."""
    import html as _h
    o = lambda nl, en, de, r: {'t': L3(nl, en, de), 'r': r}
    M = [
        ('09:00', L3('De truck staat er. Je loopt het terrein op. Wat doe je eerst?', 'The truck is in. You walk onto the site. What do you do first?', 'Der Truck ist da. Du betrittst das Gelände. Was machst du zuerst?'),
         [o('Rondlopen en de zichtlijnen vanuit het publiek bekijken.', 'Walk around and check the sightlines from the crowd.', 'Herumgehen und die Sichtlinien aus dem Publikum prüfen.', 'des'),
          o('Laptop open, de patch nog één keer nalopen.', 'Laptop open, check the patch one more time.', 'Laptop auf, den Patch noch einmal durchgehen.', 'prg'),
          o('De FOH-plek zoeken en de multi uitrollen.', 'Find the FOH spot and roll out the multicore.', 'Den FOH-Platz suchen und das Multicore ausrollen.', 'op'),
          o('Naar de LED-wand: hoeveel pixels, welke processor?', 'Straight to the LED wall: how many pixels, which processor?', 'Zur LED-Wand: wie viele Pixel, welcher Prozessor?', 'vj'),
          o('Kijken hoe het netwerk loopt, en wat je kunt automatiseren.', 'Check how the network runs, and what you could automate.', 'Schauen, wie das Netzwerk läuft und was sich automatisieren lässt.', 'dev')]),
        ('10:30', L3('Het rigplot klopt niet met wat er hangt. Twee bars zitten anders.', 'The rig plot does not match what is hanging. Two bars are different.', 'Der Rigplot passt nicht zu dem, was hängt. Zwei Traversen sind anders.'),
         [o('Het ontwerp bijschaven zodat het hier wél klopt.', 'Refine the design so it does fit here.', 'Das Design anpassen, damit es hier passt.', 'des'),
          o('De fixtures opnieuw positioneren in je showfile.', 'Reposition the fixtures in your showfile.', 'Die Scheinwerfer im Showfile neu positionieren.', 'prg'),
          o('Kijken wat het betekent voor wat je vanavond draait.', 'Work out what it means for what you run tonight.', 'Schauen, was es für heute Abend bedeutet.', 'op'),
          o('Checken of je content nog over de wand valt zoals bedoeld.', 'Check whether your content still lands on the wall as intended.', 'Prüfen, ob dein Content noch wie geplant auf der Wand sitzt.', 'vj'),
          o('Een tool bedenken die dit verschil voortaan vanzelf ziet.', 'Think up a tool that spots this difference automatically next time.', 'Ein Tool ausdenken, das diesen Unterschied künftig selbst erkennt.', 'dev')]),
        ('12:00', L3('Lunch. Waar zit je?', 'Lunch. Where are you sitting?', 'Mittagessen. Wo sitzt du?'),
         [o('Bij de productie, praten over het verloop van de avond.', 'With production, talking through the evening.', 'Bei der Produktion, den Abend durchsprechen.', 'des'),
          o('Achter je laptop, met een broodje en je cuelijst.', 'Behind your laptop, with a sandwich and your cue list.', 'Hinter dem Laptop, mit Brötchen und Cueliste.', 'prg'),
          o('Bij de crew. Een operator op een lege maag mist cues.', 'With the crew. An operator on an empty stomach misses cues.', 'Bei der Crew. Ein Operator mit leerem Magen verpasst Cues.', 'op'),
          o('Terwijl de laatste clips renderen.', 'While the last clips render.', 'Während die letzten Clips rendern.', 'vj'),
          o('Een script aan het schrijven voor wat vanochtend te lang duurde.', 'Writing a script for what took too long this morning.', 'Ein Skript schreiben für das, was heute Morgen zu lange gedauert hat.', 'dev')]),
        ('14:00', L3('Er trekt een flinke bui over het terrein.', 'A heavy shower rolls over the site.', 'Ein kräftiger Schauer zieht übers Gelände.'),
         [o('Kijken wat nat podium en grijze lucht met het beeld doen.', 'See what a wet stage and grey sky do to the picture.', 'Schauen, was nasse Bühne und grauer Himmel mit dem Bild machen.', 'des'),
          o('Je presets alvast checken voor als het mistig blijft.', 'Check your presets in case it stays misty.', 'Deine Presets prüfen, falls es neblig bleibt.', 'prg'),
          o('Tafel afdekken, rustig blijven, het komt goed.', 'Cover the desk, stay calm, it will be fine.', 'Pult abdecken, ruhig bleiben, das wird schon.', 'op'),
          o('De wand feller zetten tegen het grijze daglicht.', 'Turn the wall up against the grey daylight.', 'Die Wand gegen das graue Tageslicht heller stellen.', 'vj'),
          o('Een buienradar op je tweede scherm zetten.', 'Put a rain radar on your second screen.', 'Ein Regenradar auf den zweiten Bildschirm legen.', 'dev')]),
        ('16:00', L3('Eindelijk een donker moment om te focussen.', 'Finally a dark moment to focus.', 'Endlich ein dunkler Moment zum Fokussieren.'),
         [o('Elke positie afstemmen op de plek van de artiest.', 'Tune every position to where the artist will stand.', 'Jede Position auf den Platz des Artists abstimmen.', 'des'),
          o('Positions en palettes netjes updaten, zodat alles meeloopt.', 'Update positions and palettes neatly, so everything follows.', 'Positionen und Paletten sauber updaten, damit alles mitläuft.', 'prg'),
          o('Snel en strak, want je weet hoe weinig tijd het is.', 'Fast and tight, because you know how little time it is.', 'Schnell und sauber, weil du weißt, wie wenig Zeit es ist.', 'op'),
          o('Kijken hoe het licht en de wand elkaar raken.', 'Watch how the light and the wall meet.', 'Schauen, wie Licht und Wand sich treffen.', 'vj'),
          o('Wensen dat je fixtures zichzelf konden vinden.', 'Wish your fixtures could find themselves.', 'Dir wünschen, dass die Scheinwerfer sich selbst finden.', 'dev')]),
        ('18:00', L3('De lichtman van de headliner komt binnen met zijn eigen showfile.', 'The headliner’s LD walks in with their own showfile.', 'Der LD des Headliners kommt mit eigenem Showfile.'),
         [o('Vragen hoe zijn show bedoeld is, zodat het geheel klopt.', 'Ask how their show is meant to look, so the whole thing fits.', 'Fragen, wie seine Show gedacht ist, damit das Ganze passt.', 'des'),
          o('Samen de patch mergen zonder iets kapot te maken.', 'Merge the patch together without breaking anything.', 'Gemeinsam den Patch mergen, ohne etwas kaputtzumachen.', 'prg'),
          o('Hem een goede plek aan FOH geven en koffie.', 'Give them a good spot at FOH, and coffee.', 'Ihm einen guten Platz am FOH geben, und Kaffee.', 'op'),
          o('Vragen of hij input wil op de wand.', 'Ask whether they want an input on the wall.', 'Fragen, ob er einen Input auf der Wand will.', 'vj'),
          o('Kijken hoe zijn file in elkaar zit en wat je ervan leert.', 'See how their file is built, and what you can learn from it.', 'Schauen, wie sein File gebaut ist und was du daraus lernst.', 'dev')]),
        ('20:00', L3('Deuren open. Wat is voor jou het mooiste moment?', 'Doors open. What is the best moment for you?', 'Einlass. Was ist für dich der schönste Moment?'),
         [o('Het eerste publiek dat binnenkomt en het podium ziet.', 'The first crowd walking in and seeing the stage.', 'Das erste Publikum, das hereinkommt und die Bühne sieht.', 'des'),
          o('Alles reageert precies zoals je het geprogrammeerd hebt.', 'Everything responds exactly as you programmed it.', 'Alles reagiert genau so, wie du es programmiert hast.', 'prg'),
          o('Je eerste fader omhoog.', 'Your first fader up.', 'Dein erster Fader hoch.', 'op'),
          o('Het eerste beeld op de wand.', 'The first image on the wall.', 'Das erste Bild auf der Wand.', 'vj'),
          o('Je eigen tool die live meedraait.', 'Your own tool running live.', 'Dein eigenes Tool, das live mitläuft.', 'dev')]),
        ('21:30', L3('De DJ gaat onverwacht van 128 naar 150 BPM.', 'The DJ unexpectedly jumps from 128 to 150 BPM.', 'Der DJ springt unerwartet von 128 auf 150 BPM.'),
         [o('Mooi, de avond krijgt een tweede gezicht.', 'Nice, the night gets a second face.', 'Schön, der Abend bekommt ein zweites Gesicht.', 'des'),
          o('Je effecten staan al op de BPM, dus het loopt mee.', 'Your effects are already on the BPM, so it follows.', 'Deine Effekte hängen schon an der BPM, also läuft es mit.', 'prg'),
          o('Meetappen en meegaan, dat is het vak.', 'Tap along and go with it, that is the job.', 'Mittappen und mitgehen, das ist das Handwerk.', 'op'),
          o('Je clips schieten mee op de nieuwe beat.', 'Your clips snap to the new beat.', 'Deine Clips springen auf den neuen Beat.', 'vj'),
          o('Daarom pakt METRON het tempo gewoon van de CDJ’s.', 'That is why METRON just takes the tempo from the CDJs.', 'Deshalb holt METRON das Tempo einfach von den CDJs.', 'dev')]),
        ('23:00', L3('De headliner bouwt op naar de drop.', 'The headliner builds towards the drop.', 'Der Headliner baut auf den Drop hin.'),
         [o('Het moment waar je hele ontwerp voor gemaakt is.', 'The moment your whole design was made for.', 'Der Moment, für den dein ganzes Design gemacht ist.', 'des'),
          o('Eén knop, en alles wat je voorbereidde valt op zijn plek.', 'One button, and everything you prepared falls into place.', 'Ein Knopf, und alles Vorbereitete fällt an seinen Platz.', 'prg'),
          o('Hand op de flash, voelen wanneer het komt.', 'Hand on the flash, feeling when it comes.', 'Hand auf dem Flash, spüren, wann er kommt.', 'op'),
          o('Wit op de wand, precies op de één.', 'White on the wall, right on the one.', 'Weiß auf der Wand, genau auf die Eins.', 'vj'),
          o('Kijken of je tool het hoogtepunt goed doorgeeft.', 'Watch whether your tool passes the peak through cleanly.', 'Schauen, ob dein Tool den Höhepunkt sauber durchgibt.', 'dev')]),
        ('00:30', L3('Midden in de set valt één spot uit.', 'Mid-set, one spot dies.', 'Mitten im Set fällt ein Spot aus.'),
         [o('Niemand ziet het, want het ontwerp leunt niet op één lamp.', 'Nobody notices, because the design does not lean on one fixture.', 'Niemand merkt es, weil das Design nicht an einem Scheinwerfer hängt.', 'des'),
          o('Even uit de selectie halen, en het effect loopt door.', 'Quickly take it out of the selection, and the effect runs on.', 'Kurz aus der Auswahl nehmen, und der Effekt läuft weiter.', 'prg'),
          o('Doordraaien. De show gaat door.', 'Keep running. The show goes on.', 'Weiterfahren. Die Show geht weiter.', 'op'),
          o('Het gat even opvullen met de wand.', 'Fill the gap with the wall for a moment.', 'Die Lücke kurz mit der Wand füllen.', 'vj'),
          o('Noteren: hier wil je een melding voor.', 'Make a note: you want an alert for this.', 'Notieren: dafür willst du eine Meldung.', 'dev')]),
        ('02:00', L3('Het laatste nummer.', 'The last track.', 'Der letzte Track.'),
         [o('Alles terug naar dat ene beeld waarmee de avond begon.', 'Everything back to that one image the night started with.', 'Alles zurück zu dem einen Bild, mit dem der Abend begann.', 'des'),
          o('De cue die je dagen geleden al klaarzette.', 'The cue you prepared days ago.', 'Der Cue, den du vor Tagen vorbereitet hast.', 'prg'),
          o('Alles open. Laatste keer voluit.', 'Everything open. One last time, full out.', 'Alles auf. Ein letztes Mal voll.', 'op'),
          o('Een bedankje van de artiest op de wand.', 'A thank-you from the artist on the wall.', 'Ein Dankeschön vom Artist auf der Wand.', 'vj'),
          o('Je logt alvast hoe lang elk blok echt duurde.', 'You already log how long each block really lasted.', 'Du loggst schon, wie lange jeder Block wirklich dauerte.', 'dev')]),
        ('03:00', L3('Huislicht aan. Wat neem je mee naar huis?', 'House lights on. What do you take home?', 'Saallicht an. Was nimmst du mit nach Hause?'),
         [o('Een foto van het podium, voor de volgende keer.', 'A photo of the stage, for next time.', 'Ein Foto der Bühne, fürs nächste Mal.', 'des'),
          o('Een back-up van de showfile. Twee, eigenlijk.', 'A backup of the showfile. Two, actually.', 'Ein Backup vom Showfile. Eigentlich zwei.', 'prg'),
          o('Het gevoel van die ene drop.', 'The feeling of that one drop.', 'Das Gefühl von diesem einen Drop.', 'op'),
          o('De opname van de wand.', 'The recording of the wall.', 'Die Aufnahme der Wand.', 'vj'),
          o('Een lijstje met wat je volgende week gaat bouwen.', 'A list of what you will build next week.', 'Eine Liste mit dem, was du nächste Woche baust.', 'dev')]),
    ]
    roles = {
        'des': {'n': L3('Ontwerper', 'Designer', 'Designer:in'), 'd': L3('Jij ziet het geheel voordat er één lamp hangt. Je vraagt bij elke keuze waarom hij hier past, en je wordt gelukkig van het moment dat het publiek binnenkomt.',
                'You see the whole picture before a single fixture is hung. You ask of every choice why it fits here, and the moment the crowd walks in makes you happy.',
                'Du siehst das Ganze, bevor ein Scheinwerfer hängt. Du fragst bei jeder Entscheidung, warum sie hier passt, und der Moment, in dem das Publikum hereinkommt, macht dich glücklich.'),
                'h': 'lichtontwerp.html', 'l': L3('Zo ontwerpen wij', 'How we design', 'So designen wir')},
        'prg': {'n': L3('Programmeur', 'Programmer', 'Programmierer:in'), 'd': L3('Voor jou is een show pas goed als hij vooraf al klopt. Palettes, presets, back-ups: alles staat waar het hoort, zodat de avond zelf rustig kan blijven.',
                'For you a show is only good if it already works beforehand. Palettes, presets, backups: everything is where it belongs, so the night itself can stay calm.',
                'Für dich ist eine Show erst gut, wenn sie vorher schon stimmt. Paletten, Presets, Backups: alles ist da, wo es hingehört, damit der Abend ruhig bleiben kann.'),
                'h': 'lichtprogrammeur.html', 'l': L3('Over programmeren', 'About programming', 'Über Programmierung')},
        'op': {'n': 'Operator', 'd': L3('Jij leeft voor het moment zelf. Hand op de fader, oog op de artiest en het publiek. Als er iets misgaat blijf je rustig, want de show gaat door.',
                'You live for the moment itself. Hand on the fader, eye on the artist and the crowd. When something goes wrong you stay calm, because the show goes on.',
                'Du lebst für den Moment selbst. Hand am Fader, Blick auf Artist und Publikum. Wenn etwas schiefgeht, bleibst du ruhig, denn die Show geht weiter.'),
                'h': 'operators.html', 'l': L3('Achter de tafel', 'Behind the desk', 'Am Pult')},
        'vj': {'n': 'VJ', 'd': L3('Jij denkt in beeld en beweging. De wand is je canvas en de beat je klok. Licht en video horen voor jou bij elkaar, niet naast elkaar.',
                'You think in image and motion. The wall is your canvas and the beat your clock. For you, light and video belong together, not side by side.',
                'Du denkst in Bild und Bewegung. Die Wand ist deine Leinwand und der Beat deine Uhr. Licht und Video gehören für dich zusammen, nicht nebeneinander.'),
                'h': 'vj-visuals.html', 'l': L3('VJ en visuals', 'VJ and visuals', 'VJ und Visuals')},
        'dev': {'n': L3('Toolbouwer', 'Toolbuilder', 'Toolbauer:in'), 'd': L3('Jij ziet op elke show wat sneller, slimmer of veiliger kan, en je gaat het bouwen ook. Precies zo is ARGUS Systems ontstaan.',
                'At every show you see what could be faster, smarter or safer, and then you actually build it. That is exactly how ARGUS Systems was born.',
                'Auf jeder Show siehst du, was schneller, schlauer oder sicherer geht, und dann baust du es auch. Genau so ist ARGUS Systems entstanden.'),
                'h': 'argus.html', 'l': L3('Naar ARGUS', 'To ARGUS', 'Zu ARGUS')},
    }
    blob = _h.escape(json.dumps({'m': [{'tc': tc, 'q': q, 'a': a} for tc, q, a in M], 'r': roles}, ensure_ascii=False))
    title = L3('Call time: welke rol past bij jou? | MATRIX E.I.L.', 'Call time: which role suits you? | MATRIX E.I.L.', 'Call time: welche Rolle passt zu dir? | MATRIX E.I.L.')
    desc = L3('Draai een hele showdag mee, van 09:00 tot 03:00, in twaalf momenten. Ben jij ontwerper, programmeur, operator, VJ of toolbouwer?',
              'Run a whole show day, from 09:00 to 03:00, in twelve moments. Are you a designer, programmer, operator, VJ or toolbuilder?',
              'Erlebe einen ganzen Showtag, von 09:00 bis 03:00, in zwölf Momenten. Bist du Designer:in, Programmierer:in, Operator, VJ oder Toolbauer:in?')
    return f'''{head(title, desc)}
<body class="page-svc ct-page">
{header(CT_PAGE)}
<main>
<section class="section page-top ct" data-cue="Q1" data-cue-name="Call time" data-ct="{blob}">
  <div class="wrap">
    {cue_head('Q1', 'Call time', '09:00 → 03:00')}
    <div class="intro-line">
      <h1 class="title reveal">{L3('Welke rol<br><em>past bij jou?</em>', 'Which role<br><em>suits you?</em>', 'Welche Rolle<br><em>passt zu dir?</em>')}</h1>
      <p class="lead reveal">{L3('Een showdag, van de truck tot het huislicht. Twaalf momenten, steeds vijf keuzes. Aan het eind weet je waar jij staat als de deuren opengaan.',
                                 'One show day, from the truck to the house lights. Twelve moments, five choices each. At the end you know where you stand when the doors open.',
                                 'Ein Showtag, vom Truck bis zum Saallicht. Zwölf Momente, jeweils fünf Möglichkeiten. Am Ende weißt du, wo du stehst, wenn die Türen aufgehen.')}</p>
    </div>
    <div class="ct-box reveal">
      <div class="ct-sky"><canvas class="ct-cv" aria-hidden="true"></canvas><div class="ct-clock"><span>TC</span><b>08:00</b></div><div class="ct-steps"></div></div>
      <div class="ct-body">
        <div class="ct-intro"><button type="button" class="btn fill ct-go">{L3('Call time: 09:00', 'Call time: 09:00', 'Call time: 09:00')}</button><p>{L3('Een paar minuten. Kies wat jij echt zou doen, niet wat goed klinkt.', 'A few minutes. Pick what you would really do, not what sounds right.', 'Ein paar Minuten. Wähle, was du wirklich tun würdest, nicht was gut klingt.')}</p></div>
        <div class="ct-q" hidden><h2 class="ct-text"></h2><div class="ct-opts"></div></div>
        <div class="ct-end" hidden>
          <p class="ct-kicker">{L3('Jouw rol', 'Your role', 'Deine Rolle')}</p><h2 class="ct-role"></h2><p class="ct-desc"></p>
          <div class="ct-bars"></div>
          <div class="btns"><a class="btn fill ct-more" href="#"></a><a class="btn" href="soundcheck.html">{L3('Doe ook de soundcheck', 'Also run the soundcheck', 'Mach auch den Soundcheck')}</a><button type="button" class="btn ct-share">{L3('Deel je rol', 'Share your role', 'Rolle teilen')}</button><button type="button" class="btn ct-again">{L3('Nieuwe showdag', 'New show day', 'Neuer Showtag')}</button></div>
          <details class="ct-log"><summary>{L3('Jouw showdag als cuelijst', 'Your show day as a cue list', 'Dein Showtag als Cueliste')}</summary><ol></ol></details>
        </div>
      </div>
    </div>
  </div>
</section>
</main>
{footer(chr(10) + '<script src="assets/js/calltime.js?v=' + ver('assets/js/calltime.js') + '"></script>')}'''


AM_PAGE = 'achter-matrix.html'


def achter_page():
    """Achter MATRIX: het verhaal van Fenno, in zijn eigen woorden. Vijf cues, met een tafel vol knopjes en een ontwerp dat pas op de programmeeravond op zijn plek valt."""
    ph = lambda f: f'assets/img/proj/sportclub-jubileum/{f}'
    knobs = [L3('Deze? Zelf neergezet.', 'This one? Put it there myself.', 'Den hier? Selbst hingelegt.'),
             L3('Blackout. Gebruik ik vaker dan je denkt.', 'Blackout. I use it more than you think.', 'Blackout. Benutze ich öfter, als du denkst.'),
             L3('Dit is de belangrijkste knop: GO.', 'This is the most important button: GO.', 'Das ist der wichtigste Knopf: GO.'),
             L3('Die? Daar zit de drop onder.', 'That one? The drop lives under there.', 'Der? Da liegt der Drop drunter.'),
             L3('Ja mevrouw, die doet ook iets.', 'Yes ma’am, that one does something too.', 'Ja, die macht auch was.'),
             L3('Niet aankomen. Echt niet.', 'Do not touch. Really.', 'Nicht anfassen. Wirklich nicht.'),
             L3('Tap tempo. Of METRON, als je lui bent.', 'Tap tempo. Or METRON, if you are lazy.', 'Tap Tempo. Oder METRON, wenn du faul bist.'),
             L3('Die heb ik zelf geprogrammeerd. Elke cue.', 'I programmed that one myself. Every cue.', 'Den habe ich selbst programmiert. Jede Cue.'),
             L3('Strobe. Bewaren voor wanneer het telt.', 'Strobe. Save it for when it counts.', 'Strobe. Aufheben, bis es zählt.'),
             L3('Deze zet de koffie aan. Grapje.', 'This one turns the coffee on. Kidding.', 'Der macht den Kaffee an. Spaß.'),
             L3('Release all. Na drie uur ’s nachts.', 'Release all. After three in the morning.', 'Release all. Nach drei Uhr nachts.'),
             L3('Ook zelf neergezet. Allemaal eigenlijk.', 'Also put there myself. All of them, really.', 'Auch selbst hingelegt. Eigentlich alle.')]
    keys = ''.join(f'<button type="button" class="am-key" data-say="{k}" aria-label="{L3("Knop", "Button", "Knopf")} {i + 1}"><i></i></button>' for i, k in enumerate(knobs))
    steps = [(L3('Ontwerp', 'Design', 'Design'), L3('Het idee op papier.', 'The idea on paper.', 'Die Idee auf Papier.')),
             (L3('Fixtures regelen', 'Sourcing fixtures', 'Scheinwerfer besorgen'), L3('Genoeg materiaal voor óns idee.', 'Enough gear for our idea.', 'Genug Material für unsere Idee.')),
             (L3('Bouw', 'Build', 'Aufbau'), L3('En dan past het niet.', 'And then it does not fit.', 'Und dann passt es nicht.')),
             (L3('Programmeeravond', 'Programming night', 'Programmierabend'), L3('Alles valt op zijn plek.', 'Everything falls into place.', 'Alles fällt an seinen Platz.'))]
    st = ''.join(f'<li><b>0{i + 1}</b><span>{t}</span><em>{d}</em></li>' for i, (t, d) in enumerate(steps))
    title = L3('Achter MATRIX: het verhaal van Fenno | MATRIX E.I.L.', 'Behind MATRIX: Fenno’s story | MATRIX E.I.L.', 'Hinter MATRIX: Fennos Geschichte | MATRIX E.I.L.')
    desc = L3('Hoe MATRIX E.I.L. begon: van het bedrijf van pa naar licht, het eerste festival, Sportclub’25 en waarom we onze eigen software bouwen. In de woorden van Fenno.',
              'How MATRIX E.I.L. began: from dad’s company to lighting, the first festival, Sportclub’25 and why we build our own software. In Fenno’s words.',
              'Wie MATRIX E.I.L. begann: vom Betrieb des Vaters zum Licht, das erste Festival, Sportclub’25 und warum wir eigene Software bauen. In Fennos Worten.')
    return f'''{head(title, desc, ph('01.jpg'), ld=[ORG, crumbs((L3('Achter MATRIX', 'Behind MATRIX', 'Hinter MATRIX'), AM_PAGE))])}
<body class="page-svc am-page">
{header(AM_PAGE)}
<main>
<section class="section page-top am-hero" data-cue="Q1" data-cue-name="{L3('Achter MATRIX', 'Behind MATRIX', 'Hinter MATRIX')}">
  <div class="wrap">
    {cue_head('Q1', L3('Achter MATRIX', 'Behind MATRIX', 'Hinter MATRIX'), L3('In mijn eigen woorden', 'In my own words', 'In meinen eigenen Worten'))}
    <div class="intro-line">
      <h1 class="title reveal">{L3('Waar hij voor<br><em>geluid koos.</em>', 'Where he chose<br><em>sound.</em>', 'Wo er sich für<br><em>Ton entschied.</em>')}</h1>
      <p class="lead reveal">{L3('Als je echt ver terug wilt, kom je uit bij GTF Franzen, het bedrijf van mijn vader. Waar hij voor geluid koos, ging ik naar licht. Mijn eerste echte festival was het Leidse Ontzet Festival, in 2022. Daar begon het.',
                                 'If you really want to go back, you end up at GTF Franzen, my father’s company. Where he chose sound, I went for light. My first real festival was the Leidse Ontzet Festival, in 2022. That is where it started.',
                                 'Wenn du wirklich weit zurückgehst, landest du bei GTF Franzen, dem Betrieb meines Vaters. Wo er sich für Ton entschied, ging ich zum Licht. Mein erstes richtiges Festival war das Leidse Ontzet Festival, 2022. Da fing es an.')}</p>
    </div>
    <p class="am-sign reveal">Fenno · MATRIX E.I.L. · <a href="samenwerking-gtf.html">MATRIX × GTF →</a></p>
  </div>
</section>

<section class="section am-rant" data-cue="Q2" data-cue-name="{L3('Wat me ergert', 'What bugs me', 'Was mich ärgert')}">
  <div class="wrap">
    {cue_head('Q2', L3('Wat me ergert', 'What bugs me', 'Was mich ärgert'), L3('Even eerlijk', 'Honestly', 'Ganz ehrlich'))}
    <div class="am-split">
      <div class="reveal">
        <h2 class="display">{L3('Iedere idioot kan<br><em>een tafel bedienen.</em>', 'Any idiot can<br><em>run a desk.</em>', 'Jeder Idiot kann<br><em>ein Pult bedienen.</em>')}</h2>
        <p class="lead">{L3('Veel bedrijven denken snel geld te verdienen met goedkoop materiaal en weinig tot geen creativiteit. Maar ons vak is creatief. Een sfeer creëren, of vasthouden, lukt niet zomaar. Daar heb je feeling en inzicht voor nodig.',
                             'Lots of companies think they can make quick money with cheap gear and little to no creativity. But our craft is creative. Creating an atmosphere, or holding it, does not just happen. It takes feeling and insight.',
                             'Viele Firmen glauben, mit billigem Material und wenig bis keiner Kreativität schnelles Geld zu machen. Aber unser Handwerk ist kreativ. Eine Stimmung erzeugen oder halten passiert nicht einfach so. Dafür braucht es Gefühl und Einsicht.')}</p>
        <p class="am-q">{L3('Iedere LD kent de vraag: “Weet jij dan wat al die knopjes doen?”', 'Every LD knows the question: “So do you know what all those buttons do?”', 'Jeder LD kennt die Frage: „Weißt du denn, was all die Knöpfe machen?“')}<br><b>{L3('Ja mevrouw, dat weet ik. Ik heb ze er zelf neergezet.', 'Yes ma’am, I do. I put them there myself.', 'Ja, das weiß ich. Ich habe sie selbst dorthin gelegt.')}</b></p>
      </div>
      <div class="am-desk reveal" aria-label="{L3('Probeer de knopjes', 'Try the buttons', 'Probier die Knöpfe')}">
        <div class="am-lcd"><span>{L3('Weet jij wat ze doen? Druk maar.', 'Do you know what they do? Go on, press.', 'Weißt du, was sie tun? Drück ruhig.')}</span></div>
        <div class="am-keys">{keys}</div>
        <div class="am-fd"><i></i><i></i><i></i><i></i><i></i></div>
      </div>
    </div>
  </div>
</section>

<section class="section am-proud" data-cue="Q3" data-cue-name="Sportclub’25">
  <div class="wrap">
    {cue_head('Q3', L3('Waar ik het trotst op ben', 'What I am proudest of', 'Worauf ich am stolzesten bin'), 'Sportclub’25 · 100 jaar')}
    <div class="intro-line">
      <h2 class="title reveal">{L3('Cliché,<br><em>ik weet het.</em>', 'A cliché,<br><em>I know.</em>', 'Klischee,<br><em>ich weiß.</em>')}</h2>
      <p class="lead reveal">{L3('Sportclub’25, honderd jaar. Niet alleen omdat het in ons dorp was, maar om het hele plaatje. Het ontwerpproces, genoeg fixtures regelen voor ons idee, en dan de bouw, waarbij blijkt dat het ontwerp in het echt helemaal niet past bij hoe de tent en de Layher zijn neergezet. Tot die avond van het programmeren, waarop alles gewoon op zijn plek valt.',
                                 'Sportclub’25, a hundred years. Not just because it was in our village, but because of the whole picture. The design process, sourcing enough fixtures for our idea, and then the build, where it turns out the design does not fit at all with how the tent and the Layher were actually placed. Until that night of programming, when everything just falls into place.',
                                 'Sportclub’25, hundert Jahre. Nicht nur, weil es in unserem Dorf war, sondern wegen des ganzen Bildes. Der Designprozess, genug Scheinwerfer für unsere Idee besorgen, und dann der Aufbau, bei dem sich zeigt, dass das Design in echt gar nicht zu dem passt, wie Zelt und Layher stehen. Bis zu dem Abend des Programmierens, an dem einfach alles an seinen Platz fällt.')}</p>
    </div>
    <div class="am-build reveal">
      <svg class="am-plan" viewBox="0 0 400 180" aria-hidden="true">
        <rect class="tent" x="20" y="20" width="360" height="140"/>
        <g class="poles"><rect x="60" y="20" width="6" height="140"/><rect x="167" y="20" width="6" height="140"/><rect x="227" y="20" width="6" height="140"/><rect x="334" y="20" width="6" height="140"/></g>
        <g class="truss"><rect x="40" y="46" width="320" height="8"/><rect x="40" y="96" width="320" height="8"/><rect x="40" y="132" width="320" height="8"/><rect x="100" y="40" width="8" height="106"/><rect x="292" y="40" width="8" height="106"/></g>
        <g class="dots"><circle cx="80" cy="50" r="4"/><circle cx="130" cy="50" r="4"/><circle cx="200" cy="50" r="4"/><circle cx="270" cy="50" r="4"/><circle cx="320" cy="50" r="4"/><circle cx="80" cy="100" r="4"/><circle cx="150" cy="100" r="4"/><circle cx="250" cy="100" r="4"/><circle cx="320" cy="100" r="4"/></g>
      </svg>
      <ol class="am-steps">{st}</ol>
    </div>
    <div class="am-photos reveal"><img src="{ph('01.jpg')}" alt="Sportclub’25" loading="lazy" width="1600" height="1066"><img src="{ph('08.jpg')}" alt="Sportclub’25" loading="lazy" width="1600" height="1066"><img src="{ph('30.jpg')}" alt="Sportclub’25" loading="lazy" width="1600" height="1066"></div>
    <div class="am-geil reveal">
      <p>{L3('Twee van mijn hoogtepunten tot nu toe: Jan Smit op de zondag, en Miljö op de maandag. De geluidsman van Miljö keek de hele show vol verbazing achterom en schreeuwde:', 'Two of my highlights so far: Jan Smit on the Sunday, and Miljö on the Monday. Miljö’s sound engineer kept looking back in amazement the whole show and shouting:', 'Zwei meiner bisherigen Höhepunkte: Jan Smit am Sonntag und Miljö am Montag. Der Tontechniker von Miljö schaute die ganze Show staunend nach hinten und rief:')}</p>
      <strong class="am-shout" aria-label="Super geil">SUPER GEIL</strong>
      <small>{L3('Hij was Duits. Dus niet in die context.', 'He was German. So not in that context.', 'Er war Deutscher. Also genau in dem Kontext.')}</small>
    </div>
    <a class="link-arrow reveal" href="project-sportclub-jubileum.html">{L3('Bekijk Sportclub’25', 'View Sportclub’25', 'Sportclub’25 ansehen')}</a>
  </div>
</section>

<section class="section am-lazy" data-cue="Q4" data-cue-name="ARGUS">
  <div class="wrap">
    {cue_head('Q4', L3('Waarom we zelf bouwen', 'Why we build our own', 'Warum wir selbst bauen'), 'ARGUS METRON')}
    <div class="am-split">
      <div class="reveal">
        <h2 class="display">{L3('Te veel,<br><em>te moeilijk.</em>', 'Too much,<br><em>too hard.</em>', 'Zu viel,<br><em>zu schwer.</em>')}</h2>
        <p class="lead">{L3('Vroeger hing ik een rij programma’s aan elkaar om het tempo van de DJ in mijn tafel te krijgen. Dat is te veel, te moeilijk en het loont niet. Dus dacht ik: dit moet makkelijker kunnen, als we het gewoon zelf in één eigen software zetten.',
                             'I used to chain a whole row of programs together to get the DJ’s tempo into my desk. That is too much, too hard, and not worth it. So I thought: this has to be easier if we just put it all into one piece of software of our own.',
                             'Früher habe ich eine ganze Reihe Programme aneinandergehängt, um das Tempo des DJs ins Pult zu bekommen. Das ist zu viel, zu schwer und lohnt sich nicht. Also dachte ich: Das muss einfacher gehen, wenn wir alles in eine eigene Software packen.')}</p>
        <p class="lead">{L3('Zo is ARGUS METRON ontstaan: een multitool voor BPM en alles wat met de show te maken heeft. Of gewoon voor als je lui bent en niet meer aan een BPM-fader wilt komen.', 'That is how ARGUS METRON was born: a multitool for BPM and everything show-related. Or simply for when you are lazy and do not want to touch a BPM fader any more.', 'So ist ARGUS METRON entstanden: ein Multitool für BPM und alles rund um die Show. Oder einfach, wenn du faul bist und keinen BPM-Fader mehr anfassen willst.')} <b>{L3('Zoals ik.', 'Like me.', 'Wie ich.')}</b></p>
        <div class="btns"><a class="btn fill" href="argus-metron.html">ARGUS METRON</a><a class="btn" href="argus.html">ARGUS Systems</a></div>
      </div>
      <div class="am-chain reveal" aria-hidden="true">
        <div class="am-old"><span></span><span></span><span></span><span></span><span></span></div>
        <div class="am-arrow">↓</div>
        <div class="am-new">METRON</div>
      </div>
    </div>
  </div>
</section>

<section class="section am-next" data-cue="Q5" data-cue-name="{L3('Jij?', 'You?', 'Du?')}">
  <div class="wrap">
    {cue_head('Q5', L3('Jij?', 'You?', 'Du?'), '')}
    <div class="am-cards reveal">
      <a href="soundcheck.html"><b>Soundcheck</b><span>{L3('Zitten we op één lijn?', 'Are we in phase?', 'Sind wir in Phase?')}</span></a>
      <a href="call-time.html"><b>Call time</b><span>{L3('Welke rol past bij jou?', 'Which role suits you?', 'Welche Rolle passt zu dir?')}</span></a>
      <a href="waarom-matrix.html"><b>{L3('Waarom MATRIX', 'Why MATRIX', 'Warum MATRIX')}</b><span>{L3('Niet nog een lichtbedrijf.', 'Not another lighting company.', 'Nicht noch eine Lichtfirma.')}</span></a>
    </div>
  </div>
</section>
{contact_block('Q6')}
</main>
{footer(chr(10) + '<script src="assets/js/achter.js?v=' + ver('assets/js/achter.js') + '"></script>')}'''


def desk_teaser(q):
    """Blok onderaan de homepage dat naar de lichttafel leidt."""
    return f'''<section class="section lt-teaser" data-cue="{q}" data-cue-name="{L3('De tafel', 'The desk', 'Das Pult')}">
  <div class="beams" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="wrap">
    {cue_head(q, L3('De tafel', 'The desk', 'Das Pult'), L3('Jouw beurt', 'Your turn', 'Du bist dran'))}
    <div class="intro-line">
      <h2 class="title reveal">{L3('Jij hebt<br><em>de tafel.</em>', 'The desk<br><em>is yours.</em>', 'Du hast<br><em>das Pult.</em>')}</h2>
      <div class="reveal">
        <p class="lead">{L3('Wat wij elke show doen, kun je hier zelf proberen. Een podium, een rig en een lichttafel: faders omhoog, kleur kiezen, tappen op de beat en de drop raken.',
                            'What we do every show, you can try yourself here. A stage, a rig and a lighting desk: faders up, pick a colour, tap the beat and hit the drop.',
                            'Was wir bei jeder Show machen, kannst du hier selbst ausprobieren. Eine Bühne, ein Rig und ein Lichtpult: Fader hoch, Farbe wählen, den Beat tappen und den Drop treffen.')}</p>
        <a class="btn fill" href="{DESK_PAGE}">{L3('Neem de tafel over', 'Take over the desk', 'Übernimm das Pult')}</a>
      </div>
    </div>
  </div>
</section>'''


def desk_page():
    def fader(key, label, val):
        return f'<label class="lt-fd"><input type="range" min="0" max="100" value="{val}" data-f="{key}" aria-label="{label}"><b>{val}</b><span>{label}</span></label>'
    def btn(attr, val, label, on=False, extra=''):
        return f'<button type="button" class="lt-b{" on" if on else ""}" data-{attr}="{val}"{extra}><i></i>{label}</button>'
    faders = ''.join([fader('master', 'Master', 90), fader('spots', 'Spots', 100), fader('floor', L3('Vloer', 'Floor', 'Boden'), 80),
                      fader('blind', 'Blinders', 0), fader('haze', 'Haze', 60), fader('speed', L3('Snelheid', 'Speed', 'Tempo'), 50)])
    cols = ''.join(btn('col', k, n, k == 'm') for k, n in [('w', L3('Wit', 'White', 'Weiß')), ('m', 'Magenta'), ('p', 'Petrol'), ('a', 'Amber'),
                                                           ('r', L3('Rood', 'Red', 'Rot')), ('u', 'UV'), ('split', 'Split')])
    poss = ''.join(btn('pos', k, n, k == 'fan') for k, n in [('fan', L3('Fan', 'Fan', 'Fächer')), ('recht', L3('Recht', 'Straight', 'Gerade')),
                                                             ('kruis', L3('Kruis', 'Cross', 'Kreuz')), ('publiek', L3('Publiek', 'Crowd', 'Publikum'))])
    fxs = ''.join(btn('fx', k, n, k == 'sweep') for k, n in [('sweep', 'Sweep'), ('bally', 'Ballyhoo'), ('chase', 'Chase'), ('wave', L3('Golf', 'Wave', 'Welle')), ('off', L3('Stil', 'Hold', 'Halt'))])
    title = L3('Neem de tafel over | MATRIX E.I.L.', 'Take over the desk | MATRIX E.I.L.', 'Übernimm das Pult | MATRIX E.I.L.')
    desc = L3('Sta zelf achter de lichttafel: een podium met moving heads, blinders en haze, en een tafel met faders, kleuren, effecten en tap tempo. Probeer het in je browser.',
              'Stand behind the lighting desk yourself: a stage with moving heads, blinders and haze, and a desk with faders, colours, effects and tap tempo. Try it in your browser.',
              'Steh selbst am Lichtpult: eine Bühne mit Moving Heads, Blindern und Haze und ein Pult mit Fadern, Farben, Effekten und Tap-Tempo. Probier es im Browser aus.')
    return f'''{head(title, desc)}
<body class="desk-page">
{header(DESK_PAGE)}
<main>
<section class="section page-top lt" data-cue="Q1" data-cue-name="{L3('De tafel', 'The desk', 'Das Pult')}">
  <div class="wrap">
    {cue_head('Q1', L3('De tafel', 'The desk', 'Das Pult'), L3('Jij draait de show', 'You run the show', 'Du fährst die Show'))}
    <div class="intro-line">
      <h1 class="title reveal">{L3('Jij hebt<br><em>de tafel.</em>', 'The desk<br><em>is yours.</em>', 'Du hast<br><em>das Pult.</em>')}</h1>
      <p class="lead reveal">{L3('Faders omhoog, kleur kiezen, tappen op de beat. Klik of sleep op het podium en de spots volgen je. Houd Blinders of Strobe ingedrukt voor de drop.',
                                 'Faders up, pick a colour, tap the beat. Click or drag on the stage and the spots follow you. Hold Blinders or Strobe for the drop.',
                                 'Fader hoch, Farbe wählen, den Beat tappen. Klick oder zieh auf der Bühne und die Spots folgen dir. Halte Blinder oder Strobe für den Drop gedrückt.')}</p>
    </div>
    <div class="lt-rig reveal">
      <canvas class="lt-stage" aria-label="{L3('Podium met lichtshow. Klik of sleep om de spots te richten.', 'Stage with light show. Click or drag to aim the spots.', 'Bühne mit Lichtshow. Klick oder zieh, um die Spots auszurichten.')}"></canvas>
      <div class="lt-hud"><span class="lt-st">{L3('Klaar', 'Ready', 'Bereit')}</span><span class="lt-bpm"><b>128</b> BPM</span></div>
    </div>
    <div class="lt-desk reveal" role="group" aria-label="{L3('Lichttafel', 'Lighting desk', 'Lichtpult')}">
      <div class="lt-sec lt-faders"><h3>Faders</h3><div class="lt-fdrow">{faders}</div></div>
      <div class="lt-sec"><h3>{L3('Kleur', 'Colour', 'Farbe')}</h3><div class="lt-grid">{cols}</div>
        <h3>{L3('Positie', 'Position', 'Position')}</h3><div class="lt-grid">{poss}</div></div>
      <div class="lt-sec"><h3>{L3('Effect', 'Effect', 'Effekt')}</h3><div class="lt-grid">{fxs}</div>
        <h3>Flash</h3><div class="lt-grid lt-flash">{btn('flash', 'blinder', 'Blinders')}{btn('flash', 'strobe', 'Strobe')}{btn('bo', '1', 'Blackout')}</div></div>
      <div class="lt-sec lt-tapsec"><h3>Tempo</h3><button type="button" class="lt-tap" data-tap="1"><span>TAP</span><small>{L3('of druk T', 'or press T', 'oder drück T')}</small></button>
        <p class="lt-tip">{L3('Geen zin om te tappen? Dat doet <a href="argus-metron.html">METRON</a> voor je, rechtstreeks van de CDJ’s.', 'Don’t feel like tapping? <a href="argus-metron.html">METRON</a> does it for you, straight from the CDJs.', 'Keine Lust zu tappen? Das macht <a href="argus-metron.html">METRON</a> für dich, direkt von den CDJs.')}</p></div>
    </div>
    <div class="lt-after reveal">
      <p>{L3('Leuk voor even. Op een echte show staan er honderden lampen, een timetable en een artiest die net anders draait dan gepland. Dat is waar wij voor staan.',
             'Fun for a while. At a real show there are hundreds of fixtures, a timetable and an artist who plays just a little differently than planned. That is what we are there for.',
             'Spaß für eine Weile. Bei einer echten Show gibt es Hunderte Scheinwerfer, einen Timetable und einen Artist, der etwas anders auflegt als geplant. Dafür sind wir da.')}</p>
      <div class="btns"><a class="btn fill" href="aanvraag.html">{L3('Plan een gesprek', 'Plan a call', 'Gespräch planen')}</a><a class="btn" href="operators.html">{L3('Huur een operator', 'Hire an operator', 'Operator buchen')}</a></div>
    </div>
  </div>
</section>
</main>
{footer(chr(10) + '<script src="assets/js/desk.js?v=' + ver('assets/js/desk.js') + '"></script>')}'''


def L3(nl, en, de):
    """Tekst in NL, EN of DE, naar de taal van de pagina die nu gebouwd wordt."""
    return {'en': en, 'de': de}.get(LANG, nl)


def contact_form():
    """Contactformulier: post naar de Supabase-functie site-contact (assets/js/contact.js)."""
    types = [L3('Festival', 'Festival', 'Festival'), L3('Evenement', 'Event', 'Veranstaltung'), L3('Carnaval', 'Carnival', 'Karneval'),
             L3('Vereniging of jubileum', 'Club or anniversary', 'Verein oder Jubiläum'), L3('Bedrijfsevent', 'Corporate event', 'Firmenevent'),
             L3('Samenwerking (techbedrijf)', 'Collaboration (tech company)', 'Zusammenarbeit (Technikfirma)'), 'ARGUS', L3('Anders', 'Other', 'Sonstiges')]
    opts = ''.join(f'<option>{t}</option>' for t in types)
    opt = f'<em>{L3("optioneel", "optional", "optional")}</em>'
    return f'''<div class="cf-wrap reveal">
      <form class="cf" data-lang="{LANG}" novalidate>
        <div class="mb-hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="cf-row">
          <label><span>{L3('Naam', 'Name', 'Name')}</span><input name="name" required minlength="2" maxlength="120" autocomplete="name"></label>
          <label><span>{L3('E-mail', 'Email', 'E-Mail')}</span><input type="email" name="email" required maxlength="200" autocomplete="email"></label>
        </div>
        <div class="cf-row">
          <label><span>{L3('Organisatie', 'Organisation', 'Organisation')} {opt}</span><input name="organisation" maxlength="160" autocomplete="organization"></label>
          <label><span>{L3('Telefoon', 'Phone', 'Telefon')} {opt}</span><input type="tel" name="phone" maxlength="40" autocomplete="tel"></label>
        </div>
        <div class="cf-row">
          <label><span>{L3('Waarvoor?', 'What for?', 'Wofür?')}</span><select name="event_type"><option value="">{L3('Kies', 'Choose', 'Wählen')}</option>{opts}</select></label>
          <label><span>{L3('Datum', 'Date', 'Datum')} {opt}</span><input name="event_date" maxlength="60" placeholder="{L3('bijv. juni 2027', 'e.g. June 2027', 'z. B. Juni 2027')}"></label>
        </div>
        <label><span>{L3('Bericht', 'Message', 'Nachricht')}</span><textarea name="message" rows="4" required maxlength="4000" placeholder="{L3('Waar werk je aan, en waar kunnen we helpen?', 'What are you working on, and how can we help?', 'Woran arbeitest du, und wobei können wir helfen?')}"></textarea></label>
        <p class="cf-note">{L3('We gebruiken je gegevens alleen om te reageren', 'We only use your details to reply', 'Wir nutzen deine Daten nur für die Antwort')} (<a href="privacy.html">privacy</a>).</p>
        <button class="btn fill" type="submit">{L3('Verstuur bericht', 'Send message', 'Nachricht senden')}</button>
        <p class="cf-msg" role="alert" aria-live="assertive"></p>
      </form>
      <div class="cf-thanks" hidden tabindex="-1">
        <h3>{L3('Bericht ontvangen.', 'Message received.', 'Nachricht erhalten.')}</h3>
        <p>{L3('Je krijgt een bevestiging per mail. We reageren meestal binnen een werkdag.', 'You will get a confirmation by email. We usually reply within one working day.', 'Du bekommst eine Bestätigung per E-Mail. Wir antworten meist innerhalb eines Werktags.')}</p>
      </div>
    </div>'''


# ---------------------------------------------------------------- Home
WORK = [
    ('proj/woeesj-stock/01.jpg', 1600, 1067, 'Woeësj-Stock', 'Simpelveld, 2026', 'woeesj-stock',
     'Stage design · Lighting design<br>Programming · Live operation<br>Commissioned by GTF Franzen Sound Light Vision'),
    ('proj/sportclub-jubileum/01.jpg', 1600, 1066, 'Sportclub’25', '100 jaar jubileum, Bocholtz, 2025', 'sportclub-jubileum',
     'Stage &amp; lighting design · Visuals<br>Programming · Live operation · VJ<br>Commissioned by GTF Franzen Sound Light Vision'),
    ('proj/parkcity-live/01.jpg', 1600, 1067, 'ParkCity Live', 'Dance tent, 2026', 'parkcity-live',
     'Custom visual content · VJ<br>For WE-AV'),
    ('boiler-room.jpg', 704, 481, 'Boiler Room', 'Complex Maastricht, 2026', 'boiler-room',
     'Programming · Live operation'),
]

# (foto, titel, tekst, faderstand)
EXPERTISE = [
    ('proj/woeesj-stock/01.jpg', 'Stage &amp; lighting design',
     'Van eerste schets tot complete rig: een ontwerp dat past bij de plek, het publiek en de muziek.', 86),
    ('proj/paul-elstak/01.jpg', 'Programming &amp; live operation',
     'De show programmeren en live bedienen, zodat licht en muziek op elk moment samenvallen.', 72),
    ('proj/parkcity-live/01.jpg', 'VJ &amp; custom visual content',
     'Eigen visuals en live VJ, gemaakt voor het podium en de artiesten van jouw productie.', 93),
    ('electrisize.jpg', 'LED systems &amp; infrastructure',
     'LED-schermen en de techniek erachter: opbouw, signaal en inregelen.', 64),
]


# Uitgelicht op de home: grote festivals met foto's. Rol en opdrachtgever komen letterlijk uit het showlog.
# (slug, titel, ondertitel/stage, jaar, showlog-prefix, opdrachtgever, foto's)
HEADLINERS = [
    ('snakepit', 'Snakepit', 'Area 2 · Future', '2026', 'Snakepit', 'Spectrum AV',
     ['proj/snakepit/01.jpg', 'proj/snakepit/11.jpg', 'proj/snakepit/05.jpg', 'proj/snakepit/10.jpg']),
    ('outrageous', 'Outrageous', 'Festival · Mainstage', '2025', 'Outrageous', 'Bongers BLG',
     ['proj/outrageous/02.jpg', 'proj/outrageous/01.jpg', 'proj/outrageous/04.jpg', 'proj/outrageous/03.jpg']),
    ('usc-lustrum', 'USC Lustrum', 'Vijf showdagen', '2026', 'USC Lustrum', 'Spectrum AV',
     ['proj/usc-lustrum/01.jpg', 'proj/usc-lustrum/04.jpg', 'proj/usc-lustrum/03.jpg', 'proj/usc-lustrum/02.jpg']),
    ('electrisize', 'Electrisize', 'Main Stage &amp; Tapuya', '2026', 'Electrisize', 'Djem LED Screens',
     ['electrisize.jpg']),
]
# Grote festivals zonder eigen projectpagina, voor de lijst onder de uitgelichte shows (showlog-prefixen)
ALSO_ON = ['Paaspop', 'Pinkpop', 'Decibel Outdoor', 'Essential Festival · Harddance', 'Soenda Indoor', 'Ohm Herfstfestival',
           'Groove Garden', 'Brabants Verbond', 'Harmony of Hardcore', 'Deviate', 'Lake Dance']


def log_entry(prefix):
    return next(e for e in reversed(SHOWLOG) if e[1].startswith(prefix))


def headliners():
    slides, tabs = '', ''
    for i, (slug, t, sub, year, prefix, client, imgs) in enumerate(HEADLINERS):
        role = log_entry(prefix)[2]
        pics = ''.join(f'<img src="assets/img/{im}" alt="{t if k == 0 else ""}"{" class=\"on\"" if k == 0 else ""}{"" if i == 0 and k == 0 else " loading=\"lazy\""}>'
                       for k, im in enumerate(imgs))
        slides += f'''
      <article class="hl-slide{" on" if i == 0 else ""}" data-n="{len(imgs)}">
        <div class="hl-pics">{pics}</div>
        <div class="hl-copy wrap">
          <span class="hl-meta"><b>{i + 1:02d}</b> / {len(HEADLINERS):02d} · {year}</span>
          <h2 class="hl-title">{t}<em>{sub}</em></h2>
          <div class="hl-foot">
            <p><span>Rol</span>{role}</p>
            <p><span>Voor</span>{client}</p>
            <a class="btn fill" href="project-{slug}.html">Bekijk project</a>
          </div>
        </div>
      </article>'''
        tabs += f'<button type="button" class="hl-tab{" on" if i == 0 else ""}" data-i="{i}"><i></i><span>{year}</span>{t}</button>'
    rows = ''
    for prefix in ALSO_ON:
        year, show, role, client, slug = log_entry(prefix)
        name, _, stage = show.partition(' · ')
        nm = f'<a href="project-{slug}.html">{name}</a>' if slug else name
        rows += f'''
        <li class="reveal"><span class="f-yr">{year}</span><span class="f-nm">{nm}</span><span class="f-st">{stage}</span><span class="f-rl">{role}{" · " + client if client else ""}</span></li>'''
    return f'''
<section class="headliners" id="festivals" data-cue="Q1.5" data-cue-name="Headliners" aria-roledescription="carousel" aria-label="Uitgelichte festivals">
  <div class="hl-stage">{slides}
    <div class="hl-tabs wrap">{tabs}</div>
  </div>
</section>

<section class="section also-on" style="padding-top:clamp(70px,9vw,130px)">
  <div class="wrap">
    {cue_head('Q1.6', 'Ook op de bühne', 'Festivals')}
    <div class="intro-line">
      <h2 class="title reveal">Gedraaid op<br><em>de grote podia.</em></h2>
      <p class="lead reveal">Van Paaspop tot Decibel Outdoor: festivals waar we het licht programmeerden en live bedienden.</p>
    </div>
    <ol class="fest-list">{rows}
    </ol>
    <a class="link-arrow reveal" href="projecten.html#showlog">Alle {len(SHOWLOG)} producties sinds 2022</a>
  </div>
</section>'''


def home():
    rows = ''.join(f'''
      <article class="work-row">
        <a class="work-media unveil rm" href="project-{slug}.html"><img src="assets/img/{img}" alt="{t}" width="{w}" height="{h}" loading="lazy"></a>
        <div class="work-copy reveal">
          <span class="cueno">Q2.{i + 1}</span>
          <h3>{t}</h3>
          <span class="meta">{meta}</span>
          <p class="disc">{disc}</p>
          <a class="link-arrow" href="project-{slug}.html">Bekijk project</a>
        </div>
      </article>''' for i, (img, w, h, t, meta, slug, disc) in enumerate(WORK))
    ticks = ''.join(f'<span>{n}</span>' for n in ['+10', '0', '-10', '-20', '-∞'])
    desk = ''.join(f'''
      <a class="ch reveal" href="{DIENSTEN[i]['slug']}.html" style="--v:{v}%">
        <div class="ph" aria-hidden="true"><img src="assets/img/{img}" alt="" loading="lazy"></div>
        <div class="top"><span>CH <b>{i + 1:02d}</b></span><span>{v}%</span></div>
        <div class="fader" aria-hidden="true"><div class="ticks">{ticks}</div><div class="lvl"></div><div class="knob"></div></div>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="ch-more">Meer over {DIENSTEN[i]['short'].lower()} →</span>
      </a>''' for i, (img, t, d, v) in enumerate(EXPERTISE))
    ticker = ''.join(f'<span>{t}</span><i>GO</i>' for _, t, _, _ in EXPERTISE) * 2
    steps = ''.join(f'''
      <li class="reveal"><span class="sn">0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>''' for i, (t, d) in enumerate(STEPS))
    clients = ''.join(f'<li><a href="samenwerking-gtf.html">{c}</a></li>' if c == GTF else f'<li>{c}</li>' for c in CLIENTS)
    strip = ''.join(f'<img src="assets/img/galerij/{n:02d}.jpg" alt="" width="1400" height="933" loading="lazy">' for n in [2, 3, 6, 7, 8, 9, 11, 12])
    return f'''{head("MATRIX E.I.L. | Stage, licht, visuals en LED", "MATRIX E.I.L. verzorgt stage- en lichtontwerp, programmering, live operation, VJ en LED-techniek voor live producties.")}
<body class="home">
<span class="visually-hidden">MATRIX E.I.L.: lichtontwerp, lichtprogrammering, VJ en LED voor festivals en evenementen.</span>
{header('index.html')}
<main>
<section class="hero" data-cue="Q1" data-cue-name="Opening">
  <img class="hero-bg" src="assets/img/hero.jpg" alt="" fetchpriority="high">
  <img class="hero-lit" src="assets/img/hero.jpg" alt="" aria-hidden="true">
  <h1 class="hero-h1"><img class="hero-tekst" src="assets/img/hero-tekst.png" alt="Execution is the chariot of genius." width="1600" height="518"><span class="blake" aria-hidden="true">— William Blake</span></h1>
  <div class="hud">
    <span class="tl">Q1 · <b>Opening</b></span>
    <span class="tr">Scene <b>01</b> / 06</span>
  </div>
  <div class="hero-pitch wrap">
    <p>Het complete visuele plaatje voor festivals en evenementen. Van lichtontwerp tot laatste cue.</p>
    <div class="btns"><a class="btn fill" href="aanvraag.html">Plan een gesprek</a><a class="btn" href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></div>
  </div>
</section>

<div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}</div></div>
{headliners()}

<section class="section" id="werk" data-cue="Q2" data-cue-name="Selected work">
  <div class="wrap">
    {cue_head('Q2', 'Selected work', '2024 – 2026')}
    <div class="intro-line">
      <h2 class="title reveal">Selected<br><em>work.</em></h2>
      <p class="lead reveal">MATRIX geeft vorm aan de voorwaarden voor dat moment. Een greep uit de producties waar we licht, beeld en LED neerzetten.</p>
    </div>
    <div class="work-list">{rows}
    </div>
  </div>
</section>

{show_map('Q2.5')}

<section class="section" style="padding-top:0" data-cue="Q3" data-cue-name="Disciplines">
  <div class="wrap">
    {cue_head('Q3', 'Disciplines', '4 kanalen · 1 beeld')}
    <div class="intro-line">
      <h2 class="title reveal">Vier disciplines,<br><em>één beeld.</em></h2>
      <p class="lead reveal">Vier kanalen op dezelfde tafel. Pas als ze samen omhoog gaan, ontstaat het beeld.</p>
    </div>
    <div class="desk">{desk}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    {cue_head('Q3.5', 'Zo werken we', 'Voor organisaties')}
    <div class="intro-line">
      <h2 class="title reveal">Eén partij,<br><em>één beeld.</em></h2>
      <p class="lead reveal">Ontwerp, programmering, visuals en LED in één hand. Dat scheelt afstemming, en het beeld op je podium vertelt één verhaal.</p>
    </div>
    <ol class="steps">{steps}
    </ol>
    <div class="clients reveal">
      <span class="tag">Ingehuurd door en samengewerkt met</span>
      <ul>{clients}</ul>
    </div>
  </div>
</section>

<section class="photo-break" data-cue="Q4" data-cue-name="Manifest">
  <img src="assets/img/saloon.jpg" srcset="assets/img/saloon-1200.jpg 1200w, assets/img/saloon.jpg 2400w" sizes="100vw" alt="Festivalpodium met licht, rook en publiek" width="2400" height="1600" loading="lazy">
  <canvas class="embers" aria-hidden="true"></canvas>
  <div class="wrap"><span class="tag reveal"><b>Q4</b> · Manifest</span><h2 class="reveal">Het bestaat<br>maar <em>even.</em></h2>
    <p class="fire-quote reveal">“Zij was altijd, is en zal zijn: een eeuwig levend vuur.”<cite>Heraclitus</cite></p></div>
</section>

<section class="section" style="padding-top:clamp(40px,6vw,80px)">
  <div class="wrap manifest-grid">
    <p class="scrub">Maanden voorbereiding voor een moment dat zich nooit precies laat herhalen. Dezelfde ruimte, dezelfde muziek, dezelfde techniek, en toch iedere keer iets anders.</p>
    <div class="side reveal">
      <p>Dat fascineert ons aan liveproducties. Je kunt alles voorbereiden, maar pas met mensen in de ruimte ontdek je wat het wordt.</p>
      <p>MATRIX geeft vorm aan de voorwaarden voor dat moment. Met ideeën, techniek en mensen die hun vak verstaan. Wat het uiteindelijk betekent, ontstaat tussen het podium en het publiek.</p>
    </div>
  </div>
</section>

<section class="section quote-block" style="padding-top:0">
  <div class="wrap reveal">
    <blockquote>Niemand stapt twee keer in dezelfde rivier.</blockquote>
    <cite>Heraclitus</cite>
  </div>
</section>

<div class="strip" aria-hidden="true"><div class="strip-track">{strip}{strip}</div></div>

<section class="argus-teaser" style="margin-top:clamp(80px,10vw,140px)" data-cue="Q5" data-cue-name="Argus">
  <div class="wrap">
    <div class="copy">
      {cue_head('Q5', 'Argus Systems', 'In ontwikkeling')}
      <div class="reveal">
        <h2 class="title">Honderd ogen<br>op <em>de show.</em></h2>
        <p>ARGUS Systems is de softwaretak van MATRIX, vernoemd naar Argus Panoptes, de wachter met honderd ogen. Twaalf tools voor licht, video en productie, gebouwd op de vloer en getest waar het telt: live, in het veld.</p>
        <div class="chips"><span>CHRONOS</span><span>BIFROST</span><span>IRIS</span><span class="t">AXIS</span><a class="t beta" href="argus-metron-beta.html">METRON · BETA</a><span class="t">HOROS</span><span class="t">KANON</span><span class="t">+5</span></div>
        <a class="btn" href="argus.html">Open de regiekamer</a>
      </div>
    </div>
    <div class="teaser-eye reveal"><img src="assets/img/argus/argus-embleem.png" alt="ARGUS Systems embleem" width="400" height="399" loading="lazy"></div>
  </div>
</section>

{desk_teaser('Q6')}

{contact_block('Q7')}
</main>
{metron_signal()}
{footer(chr(10) + '<script src="assets/js/metron-signal.js?v=' + ver('assets/js/metron-signal.js') + '"></script>' + chr(10) + '<script src="assets/js/showmap.js?v=' + ver('assets/js/showmap.js') + '"></script>')}'''


def metron_signal():
    """Inschuivend ARGUS-signaal op de home dat naar de METRON beta-aanmelding wijst (gedrag: assets/js/metron-signal.js)."""
    def L(nl, en, de):
        return {'en': en, 'de': de}.get(LANG, nl)
    href = 'en/' + METRON_BETA if LANG == 'de' else METRON_BETA
    return f'''<aside class="mt-sig" id="metron-signal" aria-label="ARGUS Metron beta" hidden>
  <div class="mt-scan" aria-hidden="true"></div>
  <div class="mt-top"><span class="mt-live"><i></i>{L('Inkomend signaal', 'Incoming signal', 'Eingehendes Signal')}</span><span class="mt-src">PRO DJ LINK</span>
    <button class="mt-x" type="button" aria-label="{L('Verkleinen', 'Minimise', 'Minimieren')}">×</button></div>
  <div class="mt-body">
    <div class="mt-id"><img src="assets/img/argus/metron-logo.webp" alt="ARGUS Metron" width="891" height="414" loading="lazy"><span class="mt-state">{L('Beta open', 'Beta open', 'Beta offen')}</span></div>
    <div class="mt-bpm" aria-hidden="true"><span class="mt-v">000.0</span><small>BPM · <b class="mt-lock">{L('zoeken', 'syncing', 'sucht')}</b></small></div>
  </div>
  <div class="mt-beats" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <p class="mt-h">{L('Het tempo van de DJ, <em>automatisch in je lichttafel.</em>', 'The DJ’s tempo, <em>straight into your console.</em>', 'Das Tempo des DJs, <em>automatisch im Lichtpult.</em>')}</p>
  <p class="mt-p">{L('Test METRON als eerste. Voor grandMA3 en Chimp, op Windows en Mac.', 'Test METRON first. For grandMA3 and Chimp, on Windows and Mac.', 'Teste METRON als Erste:r. Für grandMA3 und Chimp, auf Windows und Mac.')}</p>
  <a class="btn fill mt-go" href="{href}">{L('Meld je aan voor de beta', 'Join the beta', 'Zur Beta anmelden')}</a>
</aside>
<button class="mt-pill" type="button" hidden aria-controls="metron-signal" aria-expanded="false"><i aria-hidden="true"></i><span>METRON</span><b>beta</b></button>'''


# ---------------------------------------------------------------- Projecten
# (slug, titel, plaats/jaar, rol, opdrachtgever, losse foto als er geen set is)
PROJECTS = [
    ('woeesj-stock', 'Woeësj-Stock', 'Simpelveld, 2026', 'Stage design · Lighting design · Programming · Live operation', 'Commissioned by GTF Franzen Sound Light Vision', None),
    ('sportclub-jubileum', 'Sportclub’25', '100 jaar jubileum, Bocholtz, 2025', 'Stage &amp; lighting design · Visuals · Programming · Live operation · VJ', 'Commissioned by GTF Franzen Sound Light Vision', None),
    ('parkcity-live', 'ParkCity Live', 'Dance tent, 2026', 'Custom visual content · VJ', 'For WE-AV', None),
    ('electrisize', 'Electrisize', 'Main Stage &amp; Tapuya, 2026', 'LED systems · Infrastructure · Setup &amp; commissioning', 'For Djem LED Screens', 'electrisize.jpg'),
    ('carnaval-radio', 'Carnaval Radio', '', 'VJ · Programming · Live operation (licht)', 'For Heijnens Audio - Light - Vision', None),
    ('paul-elstak', 'Complex × Paul Elstak', '', 'Programming · Live operation', 'For Stod', None),
    ('snakepit', 'Snakepit', 'Area 2 · Future, 2026', 'Programming · Live operation (licht)', 'For Spectrum AV', None),
    ('usc-lustrum', 'USC Lustrum', '2026', 'Programming · Live operation', 'For Spectrum AV', None),
    ('outrageous', 'Outrageous Festival', 'Mainstage, 2025', 'Programming · Live operation (licht)', 'For Bongers BLG', None),
    ('oranjeroes', 'OranjeRoes Festival', '', 'Programming · Live operation', 'With and for T.Y.S. Productions', None),
    ('fissafari', 'Fissafari', '2026', 'Programming · Live operation (licht)', 'For Bongers BLG', None),
    ('k3', 'K3', '2026', 'Programming · Live operation (licht)', 'For Bongers BLG', None),
    ('boiler-room', 'Boiler Room', 'Complex Maastricht, 2026', 'Programming · Live operation', '', 'boiler-room.jpg'),
    ('harmony', 'Harmony of Hardcore &amp; 7th Sunday', 'Hardnature · The High · Losjes, 2026', 'LED systems &amp; infrastructure', '', 'harmony-of-hardcore.jpg'),
]
SETS = json.loads((ROOT / 'src' / 'projects.json').read_text())


def year_of(meta):
    digits = [w.strip(',') for w in meta.split() if w.strip(',').isdigit() and len(w.strip(',')) == 4]
    return digits[-1] if digits else '—'


def projecten():
    rows, total = '', 0
    for i, (slug, t, meta, role, client, single) in enumerate(PROJECTS):
        if single:
            cover, photos = f'assets/img/{single}', [f'assets/img/{single}']
        else:
            cover = f'assets/img/proj/{slug}/cover.jpg'
            photos = [f'assets/img/proj/{slug}/{f}' for f, _, _ in SETS[slug]]
        total += len(photos)
        place = ', '.join(p for p in meta.split(', ') if not p.isdigit()) if meta else ''
        small = f'<small>{place}</small>' if place else ''
        label = f"{len(photos)} foto's" if len(photos) > 1 else '1 foto'
        rows += f'''
        <tr class="row" id="{slug}" data-title="{t}" data-cover="{cover}" data-href="project-{slug}.html" tabindex="0">
          <td class="no">{i + 1:03d}<span class="thumb"><img src="{cover}" alt="" loading="lazy"></span></td>
          <td class="show"><a href="project-{slug}.html"><strong>{t}</strong></a>{small}</td>
          <td class="role">{role}</td>
          <td class="client{'' if client else ' empty'}">{client or '—'}</td>
          <td class="yr">{year_of(meta)}</td>
          <td class="go"><span class="btnlike">{label} →</span></td>
        </tr>'''
    pages = {slug for slug, *_ in PROJECTS} | set(STORIES)
    years = []
    for span, show, role, client, slug in SHOWLOG:
        y = span[:4]
        url = press_for(y, show)
        if url:
            role += f' <a class="sl-press" href="{url}" target="_blank" rel="noopener">Artikel op Highlite ↗</a>'
        if len(span) > 4:
            show += f' <small>({span})</small>'
        if not years or years[-1][0] != y:
            years.append((y, []))
        years[-1][1].append((show, role, client, slug))
    log = ''
    for y, items in reversed(years):
        lis = ''
        for show, role, client, slug in items:
            name = f'<a href="project-{slug}.html">{show} <span aria-hidden="true">→</span></a>' if slug in pages else show
            lis += f'''
          <li><span class="sl-show">{name}</span><span class="sl-role">{role}</span><span class="sl-client">{client or '—'}</span></li>'''
        log += f'''
      <div class="sl-year reveal">
        <h3><b>{y}</b><span>{len(items)} {'productie' if len(items) == 1 else 'producties'}</span></h3>
        <ul>{lis}
        </ul>
      </div>'''
    sheet = '\n'.join(f'      <figure><img src="assets/img/galerij/{i:02d}.jpg" alt="" width="1400" height="933" loading="lazy"><figcaption><b>▸ {i:02d}A</b><span>Uit het veld</span></figcaption></figure>' for i in range(1, 13))
    return f'''{head("Projecten | MATRIX E.I.L.", f"Het logboek van MATRIX E.I.L.: {len(SHOWLOG)} producties sinds 2022, van Paaspop en Pinkpop tot Decibel Outdoor en Electrisize. Lichtontwerp, programmering, visuals en LED.", "assets/img/electrisize.jpg")}
<body class="page-log">
{header('projecten.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Show log">
  <div class="wrap">
    {cue_head('Q1', 'Show log', '2022 – 2026')}
    <div class="log-head">
      <h1 class="display reveal">Show<br><em>log.</em></h1>
      <div class="reveal">
        <p class="lead">Elke regel een productie, elke productie een eigen opdracht. Hieronder een selectie met foto's, daarna het volledige logboek sinds 2022.</p>
        <div class="log-stats"><div><b>{len(SHOWLOG)}</b><span>Producties</span></div><div><b>{total}</b><span>Foto's</span></div><div><b>’22–’26</b><span>Seizoenen</span></div></div>
      </div>
    </div>
    <table class="log reveal">
      <thead><tr><th>No.</th><th>Show</th><th>Rol</th><th>Voor</th><th>Jaar</th><th></th></tr></thead>
      <tbody>{rows}
      </tbody>
    </table>
  </div>
</section>

<section class="section" id="showlog" style="padding-top:0" data-cue="Q1.5" data-cue-name="Volledig log">
  <div class="wrap">
    {cue_head('Q1.5', 'Volledig log', f'{len(SHOWLOG)} producties')}
    <div class="intro-line">
      <h2 class="title reveal">Het hele<br><em>logboek.</em></h2>
      <p class="lead reveal">Van ontwerp tot een avond achter de tafel: alles wat we sinds 2022 draaiden, per seizoen. Per productie staat erbij wat onze rol was.</p>
    </div>
    <div class="showlog">{log}
    </div>
  </div>
</section>

<section class="section quote-block" style="padding-top:0">
  <div class="wrap reveal">
    <blockquote>The hidden attunement is better than the open.</blockquote>
    <cite>Heraclitus</cite>
  </div>
</section>

<section class="section" style="padding-top:0" data-cue="Q2" data-cue-name="Contactvel">
  <div class="wrap">
    {cue_head('Q2', 'Uit het veld', 'Contactvel · 12 frames')}
    <div class="sheet gallery reveal">
{sheet}
    </div>
  </div>
</section>
{contact_block('Q3')}
</main>
{footer()}'''


# ---------------------------------------------------------------- Over
def over():
    return f'''{head("Over | MATRIX E.I.L.", "Over MATRIX E.I.L.: stage- en lichtontwerp, programmering, visuals en LED-techniek met aandacht voor het idee en de uitvoering.", "assets/img/over-matrix.jpg")}
<body class="page-rider">
{header('over.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Rider">
  <div class="wrap">
    {cue_head('Q1', 'Rider', 'Lees voor de show')}
    <article class="rider reveal">
      <div class="rider-head">
        <div><span>Productie</span><b>MATRIX E.I.L.</b></div>
        <div><span>Document</span><b>Rider · over ons</b></div>
        <div><span>Versie</span><b>2026 · rev. 3</b></div>
        <div><span>Pagina</span><b>1 / 1</b></div>
      </div>
      <div class="rider-title">
        <h1 class="title">Ieder moment verdient een <em>eigen verhaal.</em></h1>
        <div class="stamp">Gelezen<br>voor de show</div>
      </div>

      <div class="clause" data-cue="Q2" data-cue-name="§1 Oorsprong">
        <div class="no">Artikel<b>§1</b></div>
        <div class="body">
          <h2>Oorsprong</h2>
          <p>MATRIX E.I.L. begon vanuit de wens om zelfstandig te werken en als freelancer te groeien. Onderweg werd steeds duidelijker welke manier van werken daarbij hoort, en welke overtuiging daarachter zit.</p>
          <p>Ieder evenement verdient aandacht voor zijn eigen karakter. De plek, het publiek en de aanleiding vragen telkens om nieuwe afwegingen. Daar hoort een ontwerp bij waar gedachte en moeite in zitten.</p>
          <p>Vanuit die overtuiging verbindt MATRIX stage- en lichtontwerp, programmering, visuals en LED-techniek. Met aandacht voor het idee én voor de uitvoering.</p>
          <p><a class="link-arrow" href="achter-matrix.html">{L3('Het hele verhaal, in mijn eigen woorden: Achter MATRIX', 'The whole story, in my own words: Behind MATRIX', 'Die ganze Geschichte, in meinen eigenen Worten: Hinter MATRIX')}</a></p>
          <figure class="att unveil rm" style="margin:40px 0 0;max-width:620px"><img src="assets/img/over-matrix.jpg" alt="Operator aan de lichttafel in een MATRIX-shirt" width="822" height="637" loading="lazy"></figure>
          <p class="tag" style="margin-top:14px">Bijlage A · Aan de tafel</p>
        </div>
        <p class="note"><b>NB</b>De plek, het publiek en de aanleiding bepalen het ontwerp. Niet andersom.</p>
      </div>

      <div class="clause" data-cue="Q3" data-cue-name="§2 Werkwijze">
        <div class="no">Artikel<b>§2</b></div>
        <div class="body">
          <h2>Een ontwerp moet ergens <em>over gaan.</em></h2>
          <p>Een vertrouwde opstelling is snel gekozen. Toch verdient iedere productie opnieuw de vraag: waarom past dit hier?</p>
          <p>Voor MATRIX hoort die vraag bij het vak. Kijken naar de ruimte, mogelijkheden onderzoeken en verder denken dan de eerste oplossing. De beschikbare tijd en middelen geven grenzen aan; daarbinnen blijft ruimte voor bewuste keuzes.</p>
          <p>Een eenvoudige set kan precies goed zijn. Het verschil zit in de gedachte erachter. Waarom staat iets daar? Waar gaat de aandacht naartoe? Wat draagt het bij aan de ervaring?</p>
          <p>Licht, beeld en ruimte beïnvloeden elkaar. Duisternis kan een beweging betekenis geven. Een scherm kan diepte creëren, maar ook alle aandacht opeisen. De betekenis van een onderdeel ontstaat in samenhang met de rest.</p>
          <p class="big">Die samenhang verdient zorg, van de eerste schets tot de laatste cue.</p>
        </div>
        <p class="note"><b>Checklist</b>Waarom staat het daar?<br>Waar gaat de aandacht heen?<br>Wat voegt het toe?</p>
      </div>

      <div class="clause" data-cue="Q4" data-cue-name="Bijlage B · Reel">
        <div class="no">Bijlage<b>B</b></div>
        <div class="body">
          <div class="monitor">
            <video class="reel" autoplay muted loop playsinline preload="auto" poster="assets/img/reel-poster.jpg" aria-label="Showreel met beelden van MATRIX-producties"><source src="assets/video/showreel-720.mp4" media="(max-width: 900px)" type="video/mp4"><source src="assets/video/showreel.mp4" type="video/mp4"></video>
            <div class="osd" aria-hidden="true"><span class="safe"></span><span class="rec">REC</span><span class="pgm">PGM</span><span class="tc">00:00:00:00</span><span class="src">CAM 1 · Showreel</span></div>
          </div>
          <div class="monitor-cap"><span>Programma-uitgang</span><span>Zonder geluid · 18 s loop</span></div>
        </div>
        <p class="note"><b>Monitor</b>Beelden uit het veld, van opbouw tot show.</p>
      </div>

      <div class="clause" data-cue="Q5" data-cue-name="§3 Samenwerking">
        <div class="no">Artikel<b>§3</b></div>
        <div class="body">
          <h2>Een eigen signatuur. <em>Meerdere perspectieven.</em></h2>
          <p>MATRIX heeft een persoonlijk begin. De ambitie is om vanuit die basis verder te bouwen met zelfstandige specialisten die hun eigen kennis, ideeën en oordeel meenemen.</p>
          <p>Een gedeelde overtuiging hoeft geen identieke blik op te leveren. Juist iemand die een andere vraag stelt, kan een ontwerp verder brengen. Daarvoor zijn vertrouwen, heldere afspraken en ruimte voor inhoudelijke discussie nodig.</p>
          <p class="big">Wat we willen delen, is betrokkenheid bij het resultaat. Begrijpen waarom een keuze wordt gemaakt. Aandacht hebben voor elkaars werk. En de moeite nemen om een idee zorgvuldig uit te voeren.</p>
        </div>
        <p class="note"><b>Open call</b>Zelfstandige specialist met een eigen blik? Neem contact op.</p>
      </div>
    </article>
  </div>
</section>
{contact_block('Q6')}
</main>
{footer()}'''


# ---------------------------------------------------------------- ARGUS
def eye_svg():
    """Het oog van Argus: honderd ogen in drie ringen rond een iris die de cursor volgt."""
    dots = []
    for radius, count, size in [(268, 44, 3.4), (232, 32, 2.8), (196, 24, 2.3)]:
        for k in range(count):
            a = 2 * math.pi * k / count + (radius % 7) * .1
            dots.append(f'<circle class="dot" cx="{300 + radius * math.cos(a):.1f}" cy="{300 + radius * math.sin(a):.1f}" r="{size}"/>')
    return f'''<svg class="eye" viewBox="0 0 600 600" aria-hidden="true">
      <defs><radialGradient id="irisG"><stop offset="0" stop-color="#3ccbe0" stop-opacity=".9"/><stop offset=".45" stop-color="#d9ad4f" stop-opacity=".85"/><stop offset="1" stop-color="#1a140a"/></radialGradient><clipPath id="lidClip"><path d="M120,300 Q300,140 480,300 Q300,460 120,300 Z"/></clipPath></defs>
      <circle class="ring dash" cx="300" cy="300" r="292"/>
      <circle class="ring" cx="300" cy="300" r="250"/>
      <circle class="ring dash2" cx="300" cy="300" r="214"/>
      {''.join(dots)}
      <path class="lid" d="M120,300 Q300,140 480,300 Q300,460 120,300 Z"/>
      <g clip-path="url(#lidClip)"><g class="pupil-g"><circle class="iris" cx="300" cy="300" r="74"/><circle class="pupil" cx="300" cy="300" r="30"/><circle class="glint" cx="314" cy="286" r="6"/></g></g>
    </svg>'''


# ---------------------------------------------------------------- ARGUS OS
# (slug, naam, logo, status, statusklasse, kernzin, uitleg, punten, accentkleur, demo-markup of None)
ARGUS_TOOLS = [
    ('chronos', 'CHRONOS', 'chronos.png', 'Live testing', 'live', 'Eén klok voor de hele productie.',
     'Regie, backstage, kleedkamers en FOH zien live dezelfde tijd, op elk scherm en zonder internet.',
     ['Alle stages naast elkaar, met uitloop en curfew', 'Schermen voor backstage en kleedkamers', 'Volledig offline'], 'petrol', None),
    ('axis', 'AXIS', 'axis.png', 'In test · besloten', 'test', 'Planning, magazijn en show in één systeem.',
     'Een modulair platform voor de evenementenbranche: van planning en materiaal tot schermen en accreditatie.',
     ['Planning &amp; magazijn', 'LIVE: schermen en zones aansturen', 'Accreditatie, ook voor kleinere events'], 'gold', None),
    ('metron', 'METRON', 'metron-logo.png', 'Beta · aanmelding open', 'test', 'Licht dat de beat kent.',
     'Tempo en positie in de track rechtstreeks van de DJ-set naar je licht, zodat effecten en drops vanzelf kloppen.',
     ['BPM en beatpositie live binnen', 'Tempo naar je speedmasters', 'Markers voor drops en breaks'], 'gold', None),
    ('horos', 'HOROS', 'horos.png', 'In test', 'test', 'Navigatie die weet hoe hoog je truck is.',
     'Op basis van RDW-data waarschuwt HOROS voor milieuzones en bruggen of viaducten waar je niet onderdoor past.',
     ['Milieuzones op je route', 'Doorrijhoogte per brug en viaduct', 'Live route, locatiecheck en routecheck'], 'gold', None),
    ('bifrost', 'BIFROST', 'bifrost.webp', 'In ontwikkeling · live testing', 'live', 'De brug tussen consoles, met een wachter die meekijkt.',
     'BIFROST verbindt lichttafels met elkaar en houdt tijdens de show alles in de gaten. Heimdall, de ingebouwde AI-assistent, ziet afwijkingen meteen en helpt je op het moment dat het telt.',
     ['Console bridge tussen tafels', 'Wachter die de show bewaakt', 'Heimdall AI als hulp naast de tafel'], 'petrol', 'bifrost'),
    ('visual', 'VISUAL INTELLIGENCE', 'visual-intelligence.webp', 'In ontwikkeling', 'dev', 'Richt je lampen vanaf de vloer.',
     'Positioneer lampen op locatie draadloos met een handheld, zoals een MSI Claw. Je wijst aan waar het licht moet komen en de lampen volgen. Dat maakt programmeren sneller en preciezer.',
     ['Draadloos vanaf een handheld', 'Lampen richten door aan te wijzen', 'Sneller posities en focus programmeren'], 'petrol', 'visual'),
    ('hyperion', 'HYPERION', 'hyperion.webp', 'In ontwikkeling · werking bewezen', 'dev', 'Een lichttafel in je laptop.',
     'Voor kleine evenementen zonder budget voor een echte lichttafel of lichtontwerper. HYPERION leest MVR-bestanden en maakt van een pc of laptop een overzichtelijke lichttool.',
     ['MVR-bestanden inlezen', 'Draait op een gewone pc of laptop', 'Gemaakt voor kleine events'], 'magenta', 'hyperion'),
    ('treehouse', 'TREEHOUSE', 'treehouse.webp', 'Live testing · Woeësj-Stock', 'live', 'Macro’s voor de Infinity Chimp.',
     'Een macrotool voor de Infinity Chimp G2 en G3 van Highlite. Bouw een reeks handelingen één keer op en roep die daarna aan met één druk.',
     ['Voor Infinity Chimp G2 en G3', 'Macro’s overzichtelijk in een boom', 'Eén druk in plaats van tien'], 'petrol', 'treehouse'),
    ('tartarus', 'TARTARUS', 'tartarus.webp', 'Vroege ontwikkeling', 'dev', 'De kluis voor je showfiles.',
     'TARTARUS spoort showfiles op, zet ze veilig weg en sorteert en filtert ze, zodat je altijd de nieuwste versie pakt. Volledig offline.',
     ['Vindt showfiles op al je schijven', 'Sorteert per show en filtert op nieuwste versie', 'Volledig offline'], 'red', 'tartarus'),
    ('kanon', 'KANON', 'kanon.webp', 'Live testing · besloten evenementen', 'live', 'Volgspots die zelf volgen.',
     'Tracking op basis van camerabeeld voor live events. KANON herkent waar de artiest staat en laat het licht meebewegen.',
     ['Tracking op basis van camerabeeld', 'Lampen volgen de artiest live', 'Gemaakt voor podium en tent'], 'petrol', 'kanon'),
    ('iris', 'IRIS', 'iris.webp', 'Vroege ontwikkeling · live testing', 'live', 'Stream Deck en Resolume, direct verbonden.',
     'Een directe koppeling van Stream Deck naar Resolume. Veel sneller en overzichtelijker dan een tussenlaag, met thumbnails die live terugkomen uit Resolume op je knoppen.',
     ['Directe koppeling, geen tussenlaag', 'Live thumbnails uit Resolume op de knoppen', 'Overzichtelijk ingedeeld per laag'], 'petrol', 'iris'),
    ('cerberus', 'CERBERUS', 'cerberus.webp', 'In test', 'test', 'De waakhond van je netwerk.',
     'CERBERUS is een data- en netwerkchecker voor live producties. De driekoppige wachter houdt in de gaten of je productienetwerk doet wat het moet doen.',
     ['Checkt je data', 'Checkt je netwerk', 'Gebouwd voor productienetwerken'], 'red', 'cerberus'),
]
DEMO_HINT = '<p class="aw-hint">Impressie · geen echte software</p>'


def aos_demo(kind):
    if kind == 'bifrost':
        return '''<div class="bf">
          <canvas class="bf-cv" width="560" height="170" aria-hidden="true"></canvas>
          <ol class="bf-log" aria-live="polite"></ol>
          <form class="bf-ask"><label class="visually-hidden" for="bf-q">Vraag Heimdall</label><input id="bf-q" autocomplete="off" placeholder="Vraag Heimdall iets, bijv. “hoe staat de backup?”"><button>Vraag</button></form>
          <div class="bf-ans"></div>
        </div>'''
    if kind == 'visual':
        return '''<div class="vi"><canvas class="vi-cv" width="560" height="300" aria-label="Bovenaanzicht van een podium: tik om de lampen te richten"></canvas>
          <div class="vi-read"><span>Doel <b class="vi-xy">—</b></span><span>Lampen <b>6 / 6</b></span><span>Verbinding <b class="ok">draadloos</b></span></div></div>'''
    if kind == 'hyperion':
        return '''<div class="hy"><div class="hy-file">showfile.mvr <b>· 24 fixtures · 3 trussen</b></div>
          <canvas class="hy-cv" width="560" height="250" aria-hidden="true"></canvas>
          <div class="hy-scenes"><button data-s="warm" class="on">Warm</button><button data-s="koel">Koel</button><button data-s="chase">Chase</button><button data-s="blind">Blinders</button></div></div>'''
    if kind == 'treehouse':
        return '''<div class="th"><ul class="th-tree">
            <li><span>Show</span><ul><li><button data-m="Opening">Opening</button></li><li><button data-m="Drop">Drop</button></li><li><button data-m="Blackout">Blackout</button></li></ul></li>
            <li><span>Programmeren</span><ul><li><button data-m="Kleurpalet">Kleurpalet</button></li><li><button data-m="Fan-out">Fan-out</button></li><li><button data-m="Wis alles">Wis alles</button></li></ul></li>
          </ul><pre class="th-out">Kies een macro.</pre></div>'''
    if kind == 'tartarus':
        return '''<div class="ta"><div class="ta-bar"><button class="ta-go">Scan opnieuw</button><span class="ta-st">Klaar</span></div>
          <div class="ta-cols"><ul class="ta-found"></ul><div class="ta-vault"></div></div></div>'''
    if kind == 'kanon':
        return '''<div class="ka"><canvas class="ka-cv" width="560" height="280" aria-hidden="true"></canvas>
          <div class="ka-bar"><button class="on" data-mode="auto">Volgen</button><button data-mode="hand">Handmatig</button><span>Lock <b class="ka-conf">98%</b></span></div></div>'''
    if kind == 'iris':
        keys = ''.join(f'<button class="ir-k" data-i="{i}" style="--h:{(i * 37) % 360}"><i></i><span>{n}</span></button>'
                       for i, n in enumerate(['Intro', 'Tunnel', 'Strobe', 'Logo', 'Nebula', 'Glitch', 'Lines', 'Fire', 'Drop', 'Smoke', 'Grid', 'Out', 'BPM', 'Flash', 'Black']))
        return f'''<div class="ir"><div class="ir-deck">{keys}</div>
          <div class="ir-out"><div class="ir-prev"><i></i><span class="ir-name">Black</span></div><div class="ir-read"><span>Resolume <b class="ok">verbonden</b></span><span>Reactietijd <b class="ir-ms">—</b></span></div></div></div>'''
    if kind == 'cerberus':
        return '''<div class="ce"><div class="ta-bar"><button class="ce-go">Check opnieuw</button><span class="ce-st">Klaar</span></div>
          <div class="ce-heads"><div><small>Apparaten</small><b class="ce-n">—</b></div><div><small>Data</small><b class="ce-d">—</b></div><div><small>Netwerk</small><b class="ce-w">—</b></div></div>
          <ul class="ce-list"></ul></div>'''
    return ''


def aos_templates():
    out = ''
    for slug, name, logo, status, cls, line, desc, pts, acc, demo in ARGUS_TOOLS:
        lis = ''.join(f'<li>{p}</li>' for p in pts)
        body = (aos_demo(demo) + DEMO_HINT) if demo else f'<ul class="aw-pts">{lis}</ul><a class="btn aw-go" href="{tool_href(slug)}#impressie">Naar de live demo →</a>'
        out += f'''
<template id="tpl-{slug}"><section class="win tool-win acc-{acc}" data-win="{slug}" aria-label="{name}">
  <div class="win-bar"><span class="win-dots"><button class="win-x" aria-label="Sluit {name}"></button><i></i><i></i></span><b>{name}</b><span class="st st-{cls}">{status}</span></div>
  <div class="win-body"><img class="aw-logo" src="assets/img/argus/{logo}" alt="ARGUS {name}" loading="lazy"><p class="aw-line">{line}</p>{body}<a class="aw-page" href="{tool_href(slug)}">Projectpagina &amp; bèta-aanmelding →</a></div>
</section></template>'''
    return out


def aos_html():
    dock = ''.join(f'<button class="dk acc-{acc}" data-open="{slug}" title="{name} · {status}"><span class="dk-g">{name[0]}</span><span class="dk-n">{name.title() if len(name) > 8 else name}</span><i class="dot st-{cls}"></i></button>'
                   for slug, name, logo, status, cls, *_ , acc, demo in ARGUS_TOOLS)
    return f'''<div class="aos reveal" id="os">
      <div class="aos-top"><img src="assets/img/argus/favicon.png" alt="" width="18" height="18"><b>ARGUS OS</b><span class="aos-v">build 0.11 · {len(ARGUS_TOOLS)} tools</span><span class="aos-sp"></span><span class="aos-eyes">ogen <b>100</b>/100</span><span class="aos-clock">--:--:--</span></div>
      <div class="aos-body">
        <nav class="aos-dock" aria-label="Tools in ARGUS OS">{dock}<button class="dk dk-t" data-open="terminal"><span class="dk-g">&gt;_</span><span class="dk-n">Terminal</span></button></nav>
        <div class="aos-desk">
          <img class="aos-mark" src="assets/img/argus/argus-embleem.png" alt="" aria-hidden="true">
          <section class="win term" data-win="terminal" aria-label="ARGUS terminal">
            <div class="win-bar"><span class="win-dots"><button class="win-x" aria-label="Sluit terminal"></button><i></i><i></i></span><b>argus — terminal</b><span class="st">tty1</span></div>
            <div class="win-body term-body"><div class="term-out" aria-live="polite"></div><form class="term-line"><label for="term-in">argus@matrix:~$</label><input id="term-in" autocomplete="off" spellcheck="false" aria-label="Typ een commando"></form></div>
          </section>
        </div>
      </div>
      <div class="aos-task"><span class="aos-hint">Klik op een tool, of typ <b>help</b> in de terminal</span><span class="aos-wins"></span></div>
    </div>
    {aos_templates()}'''


def argus_cards():
    cards = ''
    for slug, name, logo, status, cls, line, desc, pts, acc, demo in ARGUS_TOOLS[4:]:
        lis = ''.join(f'<li>{p}</li>' for p in pts)
        cards += f'''
      <article class="ac acc-{acc} reveal" id="{slug}">
        <div class="ac-logo"><img src="assets/img/argus/{logo}" alt="ARGUS {name}" loading="lazy"></div>
        <span class="st st-{cls}">{status}</span>
        <h3>{line}</h3>
        <p>{desc}</p>
        <ul>{lis}</ul>
        <div class="ac-acts"><a class="btn" href="{tool_href(slug)}">Bekijk &amp; test</a><button class="link-arrow ac-open" data-open="{slug}">Open in ARGUS OS</button></div>
      </article>'''
    cards += f'''
      <article class="ac acc-gold reveal" id="volkov">
        <div class="ac-logo"><img src="assets/img/argus/volkov-logo.webp" alt="ARGUS Volkov" loading="lazy"></div>
        <span class="st st-live">{L3('Gratis · download', 'Free · download', 'Kostenlos · Download')}</span>
        <h3>{L3('Je team live op de kaart.', 'Your team live on the map.', 'Dein Team live auf der Karte.')}</h3>
        <p>{L3('Een live teamkaart voor airsoft en milsim. Je kant ziet je live, de tegenpartij nooit. Markers, alerts, chat en een GERAAKT-knop.',
               'A live team map for airsoft and milsim. Your side sees you live, the other side never does. Markers, alerts, chat and a HIT button.',
               'Eine Live-Teamkarte für Airsoft und Milsim. Deine Seite sieht dich live, die Gegenseite nie. Marker, Alerts, Chat und ein GETROFFEN-Knopf.')}</p>
        <ul><li>{L3('Android, iPhone en web', 'Android, iPhone and web', 'Android, iPhone und Web')}</li><li>{L3('Kanten met codewoord en squads', 'Sides with codeword and squads', 'Seiten mit Codewort und Squads')}</li><li>{L3('Replay van het hele spel', 'Replay of the whole game', 'Replay des ganzen Spiels')}</li></ul>
        <div class="ac-acts"><a class="btn" href="{VOLKOV_PAGE}">{L3('Download &amp; uitleg', 'Download &amp; guide', 'Download &amp; Anleitung')}</a></div>
      </article>'''
    return cards + '''
      <article class="ac ac-next reveal">
        <div class="ac-logo"><img src="assets/img/argus/argus-embleem.png" alt="" loading="lazy"></div>
        <span class="st">Volgende</span>
        <h3>Het dertiende oog?</h3>
        <p>Loop je op de vloer tegen iets aan waar nog geen goede tool voor is? Vertel het ons. De beste ideeën komen uit het veld.</p>
        <a class="btn" href="#contact">Deel je idee</a>
      </article>'''


def argus_stages():
    """Roadmap op argus.html, uit ROADMAP_STAGE_OF. Beta (4) valt hier onder Live testing."""
    info = [('Concept', 'Een probleem dat we op de vloer zelf tegenkwamen.'),
            ('Ontwikkeling', 'Eerste versies, gebouwd rond hoe een productie echt loopt.'),
            ('Test', 'Intern en met operators uittesten en bijschaven.'),
            ('Live testing', 'Draaien op echte evenementen, onder echte druk.'),
            ('Release', 'Beschikbaar voor andere producties en operators.')]
    cur = max(min(v, 3) for v in ROADMAP_STAGE_OF.values())
    out = ''
    for i, (h, p) in enumerate(info):
        who = ''.join(f'<span{" class=\"f\"" if i == 3 else ""}>{t[1]}</span>' for t in ARGUS_TOOLS if min(ROADMAP_STAGE_OF.get(t[0], 1), 3) == i)
        cls = 'now' if i >= 2 and i <= cur else 'done' if i < 2 else ''
        out += f'      <div class="stage {cls}"><div class="pt"></div><h4>{h}</h4><p>{p}</p>' + (f'<div class="who">{who}</div>' if who else '') + '</div>\n'
    return out.rstrip('\n')


def argus():
    tools = (ROOT / 'src' / 'argus-tools.html').read_text()
    for _t in ARGUS_TOOLS[:4]:
        tools = re.sub(rf'(id="{_t[0]}".*?</ul>)', lambda m, t=_t: m.group(1) + (f'\n      <a class="btn tool-more" href="{tool_href(t[0])}">{T("Meer over AXIS · vraag een demo aan", "More about AXIS · request a demo", "Mehr über AXIS · Demo anfragen")}</a>' if t[0] == 'axis' else
        f'\n      <a class="btn tool-more" href="{tool_href(t[0])}">Meer over {t[1]} · word bèta-tester</a>' if t[0] != 'metron' else
        f'\n      <div class="tool-more-row"><a class="btn fill tool-more" href="{METRON_BETA}">{T("Meld je aan voor de METRON beta", "Sign up for the METRON beta")}</a><a class="link-arrow" href="{tool_href(t[0])}">{T("Meer over METRON", "More about METRON")}</a></div>'), tools, count=1, flags=re.S)
    return f'''{head("ARGUS Systems | MATRIX E.I.L.", "ARGUS Systems is de softwaretak van MATRIX E.I.L.: CHRONOS, AXIS, METRON, HOROS, BIFROST, VISUAL INTELLIGENCE, HYPERION, TREEHOUSE, TARTARUS, KANON, IRIS en CERBERUS. Software voor licht, video en productie, gebouwd vanuit de praktijk.", "assets/img/chronos-overzicht.jpg", "assets/img/argus/favicon.png")}
<body class="argus-page">
{header('argus.html')}
<main>
<section class="ar-hero" data-cue="Q1" data-cue-name="Het oog">
  <div class="wrap">
    <div>
      <img class="logo-ar reveal" src="assets/img/argus/argus-systems.png" alt="ARGUS Systems" width="1200" height="390">
      <h1 class="reveal">Honderd ogen.<br><em>Eén show.</em></h1>
      <p class="myth reveal">Argus Panoptes, de wachter met honderd ogen, sliep nooit met alle ogen tegelijk. Er keek er altijd wel één. Dat is precies wat een productie nodig heeft.</p>
    </div>
    <div class="eye-wrap reveal">
      {eye_svg()}
      <div class="eye-cap"><b>100</b> ogen · <span class="open-count">100</span> open</div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:clamp(40px,6vw,90px)" data-cue="Q2" data-cue-name="ARGUS OS">
  <div class="wrap">
    {cue_head('Q2', 'ARGUS OS', 'argus://desktop')}
    <div class="intro-line">
      <h2 class="title reveal">Twaalf tools.<br><em>Eén wachter.</em></h2>
      <p class="lead reveal">ARGUS Systems bouwt de software die we op de vloer zelf misten, tussen de cases en op echte producties. Open hieronder een tool, sleep de vensters rond of typ een commando in de terminal.</p>
    </div>
    {aos_html()}
  </div>
</section>

<section class="section" style="padding-top:0" data-cue="Q3" data-cue-name="Roadmap">
  <div class="wrap">
    {cue_head('Q3', 'Ontwikkeling', 'Status 2026')}
    <h2 class="title reveal">Van idee<br>naar <em>het veld.</em></h2>
    <div class="roadmap reveal">
      <span class="prog"></span>
{argus_stages()}
    </div>
    <a class="link-arrow reveal" href="argus-roadmap.html" style="margin-top:28px">Volledige roadmap en updates</a>
  </div>
</section>

{tools}
<section class="section" data-cue="Q8" data-cue-name="Werkplaats">
  <div class="wrap">
    {cue_head('Q8', 'De werkplaats', 'Nieuw in ontwikkeling')}
    <div class="intro-line">
      <h2 class="title reveal">Wat er nog<br><em>aan komt.</em></h2>
      <p class="lead reveal">Acht nieuwe tools, van een kluis voor showfiles tot volgspots die zelf volgen. Elk ontstaan uit een probleem dat we op de vloer tegenkwamen.</p>
    </div>
    <div class="acards">{argus_cards()}
    </div>
  </div>
</section>
<section class="section argus-cta" id="contact" data-cue="Q9" data-cue-name="Meedoen">
  <div class="wrap">
    <div class="reveal">
      {cue_head('Q9', 'Meedoen', 'Testers gezocht')}
      <h2 class="title">Zet ARGUS in op<br><em>jouw productie.</em></h2>
    </div>
    <div class="reveal">
      <p>Wil je een van onze tools testen op jouw evenement? Kies hieronder een tool en meld je aan als bèta-tester. Een idee dat hier past? Operators en producties die mee willen bouwen, horen we graag.</p>
      <div class="tp-cta-tools">{''.join(f'<a href="{METRON_BETA if t[0] == "metron" else tool_href(t[0]) + "#beta"}">{t[1]}</a>' for t in ARGUS_TOOLS)}</div>
      <a class="btn" href="mailto:{MAIL}?subject=ARGUS%20Systems">Neem contact op</a>
    </div>
  </div>
</section>
</main>
{footer(chr(10) + '<script src="assets/js/argus.js?v=' + ver('assets/js/argus.js') + '"></script>' + chr(10) + '<script src="assets/js/argus-os.js?v=' + ver('assets/js/argus-os.js') + '"></script>')}'''


# ---------------------------------------------------------------- ARGUS productpagina's
# Per tool: bestandsnaam, vraag over de setup voor het bèta-formulier, voorbeeld en voor wie de tool is
TOOL_PAGE = {
    'chronos': ('argus-chronos.html', 'Hoeveel stages en wat voor evenement?', 'bijv. festival met 3 stages, 8.000 bezoekers',
                ['Productieleiders en stagemanagers', 'Regie en FOH', 'Festivals met meerdere stages']),
    'axis': ('argus-axis.html', 'Welke onderdelen interesseren je het meest?', 'bijv. planning, magazijn, LIVE, accreditatie',
             ['Verhuur- en productiebedrijven', 'Magazijn en planning', 'Kleinere events met accreditatie']),
    'metron': ('argus-metron.html', 'Welke DJ-spelers en lichttafel gebruik je?', 'bijv. CDJ-3000 en grandMA3 onPC',
               ['Lichtoperators bij DJ-shows', 'Clubs en dance-events', 'Wie busked op de beat']),
    'horos': ('argus-horos.html', 'Wat voor voertuig rijd je?', 'bijv. bakwagen 3,80 m hoog, Euro 5',
              ['Chauffeurs en crew onderweg', 'Verhuurbedrijven met eigen wagenpark', 'Iedereen met een hoge bus of truck']),
    'bifrost': ('argus-bifrost.html', 'Welke lichttafels gebruik je?', 'bijv. twee tafels, main en backup',
                ['Lichtoperators en programmeurs', 'Shows met meerdere tafels', 'Producties waar uitval geen optie is']),
    'visual': ('argus-visual-intelligence.html', 'Welke handheld en welke lampen gebruik je?', 'bijv. MSI Claw, 12 moving heads',
               ['Lichtprogrammeurs op locatie', 'Snelle focus- en positiesessies', 'Kleine crews met weinig tijd']),
    'hyperion': ('argus-hyperion.html', 'Wat voor evenementen doe je, met welke lampen?', 'bijv. feesten in een zaal, 16 lampen',
                 ['Kleine evenementen en verenigingen', 'Zalen zonder vaste lichtman', 'Starters die willen leren']),
    'treehouse': ('argus-treehouse.html', 'Welke Chimp gebruik je?', 'bijv. Infinity Chimp 300 G3',
                  ['Gebruikers van de Infinity Chimp G2 en G3', 'Operators die vaak dezelfde handelingen doen', 'Verhuurders met Chimp-tafels']),
    'tartarus': ('argus-tartarus.html', 'Met welke tafels en software maak je showfiles?', 'bijv. grandMA, Chimp en Resolume',
                 ['Programmeurs met veel shows', 'Bedrijven met meerdere operators', 'Iedereen die ooit de verkeerde showfile laadde']),
    'kanon': ('argus-kanon.html', 'Op wat voor podium of locatie wil je testen?', 'bijv. theater, tent of buitenpodium',
              ['Lichtoperators zonder volgspotter', 'Theater, muziek en presentaties', 'Producties met één artiest in de spot']),
    'cerberus': ('argus-cerberus.html', 'Hoe ziet je productienetwerk eruit?', 'bijv. twee tafels, 4 nodes en een LED-processor',
                 ['Lichtoperators en programmeurs', 'Productietechnici en netwerkbeheer', 'Producties waar uitval geen optie is']),
    'iris': ('argus-iris.html', 'Welke Stream Deck en Resolume-versie gebruik je?', 'bijv. Stream Deck XL, Resolume Arena 7',
             ['VJ’s en video-operators', 'Resolume-gebruikers met een Stream Deck', 'Shows waar snel schakelen telt']),
}
STAGES = ['Concept', 'Ontwikkeling', 'Test', 'Live testing', 'Release']
STAGE_OF = {'concept': 0, 'dev': 1, 'test': 2, 'live': 3, 'field': 3}
BETA_ROLES = ['Lichtoperator / programmeur', 'VJ / video', 'Productie / stagemanager', 'Verhuur- of techbedrijf', 'Organisatie / festival', 'Anders']


def tool_href(slug):
    return TOOL_PAGE[slug][0]


def tool_section(slug, q):
    """Haalt de uitgebreide sectie van een van de vier hoofdtools uit src/argus-tools.html."""
    src = (ROOT / 'src' / 'argus-tools.html').read_text()
    m = re.search(rf'<section class="tool[^"]*" id="{slug}".*?</section>', src, re.S)
    sec = m.group(0)
    sec = re.sub(r'data-cue="Q\d+"', f'data-cue="{q}"', sec, count=1)
    sec = re.sub(r'<span class="bigno"[^>]*>\d+</span>', '', sec)
    sec = sec.replace('class="tool flip"', 'class="tool"').replace(f'id="{slug}"', f'id="impressie"', 1)
    return sec


def stage_track(cls, status):
    cur = STAGE_OF[cls]
    items = ''.join(f'<li class="{"done" if i < cur else "now" if i == cur else ""}"><i></i><b>{n}</b>{"<small>" + status + "</small>" if i == cur else ""}</li>'
                    for i, n in enumerate(STAGES))
    return f'<ol class="tp-track reveal" style="--p:{cur / (len(STAGES) - 1):.3f}">{items}</ol>'


def beta_form(slug, name, question, example):
    roles = ''.join(f'<option>{r}</option>' for r in BETA_ROLES)
    return f'''<form class="beta-form reveal" data-tool="{name}" action="https://formsubmit.co/{MAIL}" method="POST">
        <input type="hidden" name="_subject" value="Bèta-aanmelding {name} · ARGUS Systems">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="Tool" value="{name}">
        <input type="text" name="_honey" class="visually-hidden" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="bf-row">
          <label><span>Naam</span><input name="Naam" required autocomplete="name"></label>
          <label><span>E-mail</span><input type="email" name="email" required autocomplete="email"></label>
        </div>
        <div class="bf-row">
          <label><span>Wat doe je?</span><select name="Rol" required><option value="" disabled selected>Kies</option>{roles}</select></label>
          <label><span>Bedrijf <em>optioneel</em></span><input name="Bedrijf" autocomplete="organization"></label>
        </div>
        <label><span>{question}</span><input name="Setup" placeholder="{example}"></label>
        <label><span>Eerstvolgende show waar je kunt testen <em>optioneel</em></span><input name="Eerstvolgende show" placeholder="bijv. maart 2027, Maastricht"></label>
        <label><span>Nog iets dat we moeten weten? <em>optioneel</em></span><textarea name="Opmerking" rows="3"></textarea></label>
        <label class="bf-ok"><input type="checkbox" name="Akkoord" value="ja" required><span>Je mag me mailen over deze bèta. Mijn gegevens worden alleen hiervoor gebruikt (<a href="privacy.html">privacy</a>).</span></label>
        <button class="btn fill" type="submit">Meld je aan als bèta-tester</button>
        <p class="bf-msg" role="status" aria-live="polite"></p>
      </form>'''


def tool_more(i, q):
    """Onderaan elke productpagina: vorige, volgende en alle ARGUS-tools."""
    slug = ARGUS_TOOLS[i][0]
    others = ''.join(f'<a class="tp-o acc-{t[8]}{" on" if t[0] == slug else ""}" href="{tool_href(t[0])}"><img src="assets/img/argus/{t[2]}" alt="" loading="lazy"><span>{t[1]}</span><i class="dot st-{t[4]}"></i></a>'
                     for t in ARGUS_TOOLS)
    prev_t, next_t = ARGUS_TOOLS[i - 1], ARGUS_TOOLS[(i + 1) % len(ARGUS_TOOLS)]
    return f'''<section class="section tp-more" data-cue="{q}" data-cue-name="Alle tools">
  <div class="wrap">
    {cue_head(q, 'Honderd ogen', 'ARGUS Systems')}
    <div class="tp-pn reveal">
      <a href="{tool_href(prev_t[0])}"><small>← Vorige</small><b>{prev_t[1]}</b></a>
      <a href="argus.html" class="tp-home"><img src="assets/img/argus/argus-embleem.png" alt="" width="60" height="60"><small>Alle tools</small></a>
      <a href="{tool_href(next_t[0])}"><small>Volgende →</small><b>{next_t[1]}</b></a>
    </div>
    <nav class="tp-others reveal" aria-label="Alle ARGUS-tools">{others}</nav>
  </div>
</section>'''


def tool_page(i):
    slug, name, logo, status, cls, line, desc, pts, acc, demo = ARGUS_TOOLS[i]
    fname, question, example, who = TOOL_PAGE[slug]
    nr = f'{i + 1:02d}'
    if demo:
        lis = ''.join(f'<li>{p}</li>' for p in pts)
        impressie = f'''<section class="section tp-demo" id="impressie" data-cue="Q3" data-cue-name="Impressie">
  <div class="wrap">
    {cue_head('Q3', 'Impressie', name.lower() + '://live')}
    <div class="tp-demo-grid">
      <div class="reveal">
        <h2 class="title">Zo voelt<br><em>{name.title() if len(name) > 8 else name}.</em></h2>
        <ul class="feat">{lis}</ul>
        <p class="tp-note">Wat je hiernaast ziet is een impressie, geen echte software. Bèta-testers werken met de echte versie.</p>
      </div>
      <section class="win solo-win acc-{acc} reveal" aria-label="Impressie van {name}">
        <div class="win-bar"><span class="win-dots"><i></i><i></i><i></i></span><b>{name}</b><span class="st st-{cls}">{status}</span></div>
        <div class="win-body solo-demo" data-demo="{demo}">{aos_demo(demo)}</div>
      </section>
    </div>
  </div>
</section>'''
    else:
        impressie = tool_section(slug, 'Q3')
    who_html = ''.join(f'<li>{w}</li>' for w in who)
    ld = [ORG, crumbs(('ARGUS Systems', 'argus.html'), (name, fname)),
          {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': f'ARGUS {name}', 'description': f'{line} {desc}',
           'applicationCategory': 'BusinessApplication', 'publisher': {'@id': BASE + '#matrix'}, 'url': BASE + fname,
           'image': BASE + 'assets/img/argus/' + logo}]
    title = f'{name} · ARGUS Systems | MATRIX E.I.L.'
    meta = f'ARGUS {name}: {line} {desc.split(". ")[0].rstrip(".")}. Status: {status.lower()}. Meld je aan als bèta-tester.'
    return f'''{head(title, meta, 'assets/img/argus/' + logo, 'assets/img/argus/favicon.png', ld)}
<body class="argus-page tool-page tp-{acc}">
{header(fname)}
<main>
<section class="tp-hero" data-cue="Q1" data-cue-name="{name}">
  <span class="tp-ghost" aria-hidden="true">{name}</span>
  <div class="wrap">
    <div class="tp-copy">
      <nav class="tp-crumbs reveal" aria-label="Kruimelpad"><a href="argus.html">ARGUS Systems</a><span>/</span><b>{name}</b><span class="tp-nr">Oog {nr} / {len(ARGUS_TOOLS)}</span></nav>
      <span class="st st-{cls} reveal">{status}</span>
      <h1 class="reveal">{line}</h1>
      <p class="lead reveal">{desc}</p>
      <div class="tp-ctas reveal"><a class="btn fill" href="{METRON_BETA if slug == 'metron' else '#beta'}">Word bèta-tester</a><a class="link-arrow" href="#impressie">Bekijk de impressie</a></div>
    </div>
    <div class="tp-sigil reveal" aria-hidden="true">
      <span class="r r1"></span><span class="r r2"></span><span class="r r3"></span><span class="orb"></span><span class="orb o2"></span>
      <img src="assets/img/argus/{logo}" alt=""{' class="jpg"' if logo.endswith('.jpg') else ''}>
    </div>
  </div>
</section>

<section class="section tp-status" data-cue="Q2" data-cue-name="Status">
  <div class="wrap">
    {cue_head('Q2', 'Status', 'build ' + nr)}
    <div class="tp-status-grid">
      <h2 class="title reveal">Waar staat<br><em>{name.title() if len(name) > 8 else name}?</em></h2>
      <div>
        {stage_track(cls, status)}
        <div class="tp-who reveal"><h3>Gemaakt voor</h3><ul>{who_html}</ul></div>
      </div>
    </div>
  </div>
</section>

{impressie}

<section class="section tp-beta" id="beta" data-cue="Q4" data-cue-name="Bèta">
  <div class="wrap">
    {cue_head('Q4', 'Bèta-programma', 'Testers gezocht')}
    <div class="tp-beta-grid">
      <div class="reveal">
        <h2 class="title">Test {name.title() if len(name) > 8 else name}<br><em>als eerste.</em></h2>
        <p class="lead">We bouwen ARGUS samen met mensen die op de vloer staan. Als bèta-tester werk je met de echte versie op je eigen productie, en jouw feedback gaat rechtstreeks naar de makers.</p>
        <ol class="tp-steps">
          <li><b>01</b><span>Meld je aan met dit formulier.</span></li>
          <li><b>02</b><span>We nemen persoonlijk contact op zodra er een plek vrij is.</span></li>
          <li><b>03</b><span>Je test op je eigen show en deelt wat beter kan.</span></li>
        </ol>
        <p class="tp-alt">Liever direct contact? <a href="{WHATSAPP}?text={quote('Hoi! Ik wil graag bèta-tester worden voor ARGUS ' + name + '.')}" target="_blank" rel="noopener">WhatsApp</a> of <a href="mailto:{MAIL}?subject={quote('Bèta-tester ARGUS ' + name)}">mail</a>.</p>
      </div>
      {metron_cta() if slug == 'metron' else beta_form(slug, name, question, example)}
    </div>
  </div>
</section>
{metron_field_section() if slug == 'metron' else ''}

{tool_more(i, 'Q6' if slug == 'metron' else 'Q5')}
<div id="contact"></div>
</main>
{footer(chr(10) + '<script src="assets/js/argus.js?v=' + ver('assets/js/argus.js') + '"></script>' + chr(10) + '<script src="assets/js/argus-os.js?v=' + ver('assets/js/argus-os.js') + '"></script>' + chr(10) + '<script src="assets/js/beta.js?v=' + ver('assets/js/beta.js') + '"></script>')}'''


# ---------------------------------------------------------------- ARGUS AXIS: eigen productpagina
from src import axis_content as AX
AXIS_PAGE = 'argus-axis.html'
AXIS_APP = 'https://axis.argussystems.nl/'


def axis_page():
    """De AXIS-pagina is een volwaardige productpagina in plaats van de standaard tool-pagina.
    Teksten staan in src/axis_content.py als (nl, en, de)."""
    t = lambda x: T(*x)
    idx = next(k for k, tool in enumerate(ARGUS_TOOLS) if tool[0] == 'axis')
    img = lambda n: f'assets/img/axis/{n}.webp'

    def shot(name, label, alt, eager=False):
        lazy = '' if eager else ' loading="lazy"'
        return (f'<figure class="ax-shot reveal"><figcaption><b>AXIS</b><span>{label}</span></figcaption>'
                f'<a href="{img(name)}" target="_blank" rel="noopener" aria-label="{t(AX.ENLARGE)}: {alt}">'
                f'<img src="{img(name)}" alt="{alt}"{lazy}></a></figure>')

    facts = ''.join(f'<li><b>{t(a)}</b><span>{t(b)}</span></li>' for a, b in AX.FACTS)
    big = ''
    for n, (name, label, head_, line, pts) in enumerate(AX.BIG):
        lis = ''.join(f'<li>{t(p)}</li>' for p in pts)
        big += f'''
    <article class="ax-row{' flip' if n % 2 else ''}">
      <div class="ax-row-copy reveal">
        <span class="ax-no">{n + 1:02d}</span>
        <h3>{t(head_)}</h3>
        <p>{t(line)}</p>
        <ul class="ax-pts">{lis}</ul>
      </div>
      {shot(name, label, t(head_))}
    </article>'''
    small = ''.join(f'<article class="reveal"><span class="ax-no">{n + len(AX.BIG) + 1:02d}</span><h3>{t(h)}</h3><p>{t(p)}</p></article>'
                    for n, (h, p) in enumerate(AX.SMALL))
    cmp_rows = ''.join(f'<tr><th scope="row">{t(a)}</th><td>{t(b)}</td><td>{t(c)}</td></tr>' for a, b, c in AX.CMP)
    tour_tabs = ''
    for n, (name, ttl, line) in enumerate(AX.TOUR):
        sel = 'aria-selected="true"' if n == 0 else 'aria-selected="false" tabindex="-1"'
        tour_tabs += (f'<button type="button" role="tab" id="ax-tab-{name}" {sel} aria-controls="ax-tour-view" '
                      f'data-href="{img(name)}" data-line="{t(line)}"><i>{n + 1:02d}</i><span>{t(ttl)}</span></button>')
    first = AX.TOUR[0]
    more = ''.join(f'<li>{t(m)}</li>' for m in AX.MORE)
    phases = ''.join(f'<li>{t(ph)}</li>' for ph in AX.PHASES)
    does = ''.join(f'<li>{t(d)}</li>' for d in AX.AXIS_DOES)
    tools = {tool[0]: tool for tool in ARGUS_TOOLS}
    eco = ''.join(
        f'<a class="ax-eco-tool" style="--c:{col};--r:{n + 4}" href="{tool_href(slug)}"><b>{tools[slug][1]}</b><span>{t(role)}</span></a>'
        for n, (slug, col, _span, role) in enumerate(AX.ECO))
    steps = ''.join(f'<li><b>{n + 1:02d}</b><span>{t(st)}</span></li>' for n, st in enumerate(AX.STEPS))
    faq_items = ''.join(f'<details class="qa reveal"><summary><span class="qn">{n + 1:02d}</span>{t(q)}</summary><div><p>{t(a)}</p></div></details>'
                        for n, (q, a) in enumerate(AX.FAQ))
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': t(q), 'acceptedAnswer': {'@type': 'Answer', 'text': t(a)}} for q, a in AX.FAQ]}
    f_ = AX.F
    opt = f'<em>{t(f_["opt"])}</em>'
    now_opts = ''.join(f'<option value="{o[0]}">{t(o)}</option>' for o in f_['now_opts'])
    size_opts = ''.join(f'<option>{o}</option>' for o in f_['size_opts'])
    done = t(f_['done']).replace('<', '&lt;').replace('>', '&gt;')
    title, meta = t(AX.TITLE), t(AX.META)
    ld = [ORG, crumbs(('ARGUS Systems', 'argus.html'), ('AXIS', AXIS_PAGE)),
          {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'ARGUS AXIS', 'description': meta,
           'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'inLanguage': ['nl', 'en', 'de', 'fr'],
           'publisher': {'@id': BASE + '#matrix'}, 'url': BASE + AXIS_PAGE, 'image': BASE + 'assets/img/axis/og.jpg'}, faq_ld]
    return f'''{head(title, meta, 'assets/img/axis/og.jpg', 'assets/img/argus/favicon.png', ld)}
<body class="argus-page tool-page tp-gold axis-page">
{header(AXIS_PAGE)}
<main>
<section class="ax-hero" data-cue="Q1" data-cue-name="AXIS">
  <div class="wrap">
    <nav class="tp-crumbs reveal" aria-label="Kruimelpad"><a href="argus.html">ARGUS Systems</a><span>/</span><b>AXIS</b></nav>
    <div class="ax-hero-grid">
      <div>
        <img class="ax-logo reveal" src="assets/img/argus/axis.png" alt="ARGUS AXIS" width="900" height="302">
        <h1 class="reveal">{t(AX.H1)}</h1>
      </div>
      <div class="ax-hero-side">
        <p class="lead reveal">{t(AX.LEAD)}</p>
        <div class="tp-ctas reveal"><a class="btn fill" href="#demo">{t(AX.CTA_DEMO)}</a><a class="link-arrow" href="#verder">{t(AX.CTA_MORE)}</a></div>
      </div>
    </div>
    {shot('dashboard', 'dashboard', 'AXIS dashboard', eager=True)}
    <ul class="ax-facts reveal">{facts}</ul>
  </div>
</section>

<section class="section ax-unique" id="verder" data-cue="Q2" data-cue-name="{t(AX.Q2_NAME)}">
  <div class="wrap">
    {cue_head('Q2', t(AX.Q2_NAME))}
    <div class="intro-line">
      <h2 class="title reveal">{t(AX.Q2_TITLE)}</h2>
      <p class="lead reveal">{t(AX.Q2_LEAD)}</p>
    </div>{big}
    <div class="ax-three">{small}</div>
  </div>
</section>

<section class="section ax-cmp" data-cue="Q3" data-cue-name="{t(AX.Q3_NAME)}">
  <div class="wrap">
    {cue_head('Q3', t(AX.Q3_NAME))}
    <h2 class="title reveal">{t(AX.Q3_TITLE)}</h2>
    <div class="ax-table-wrap reveal">
      <table class="ax-table">
        <thead><tr><th scope="col">{t(AX.CMP_HEAD[0])}</th><th scope="col">{t(AX.CMP_HEAD[1])}</th><th scope="col">{t(AX.CMP_HEAD[2])}</th></tr></thead>
        <tbody>{cmp_rows}</tbody>
      </table>
    </div>
  </div>
</section>

<section class="section ax-tour" id="impressie" data-cue="Q4" data-cue-name="{t(AX.Q4_NAME)}">
  <div class="wrap">
    {cue_head('Q4', t(AX.Q4_NAME), f'{len(AX.TOUR)} ' + T('schermen', 'screens', 'Bildschirme'))}
    <div class="intro-line">
      <h2 class="title reveal">{t(AX.Q4_TITLE)}</h2>
      <p class="lead reveal">{t(AX.Q4_LEAD)}</p>
    </div>
    <div class="ax-tour-grid reveal">
      <div class="ax-tabs" role="tablist" aria-orientation="vertical" aria-label="{t(AX.Q4_NAME)}">{tour_tabs}</div>
      <div class="ax-tour-view" id="ax-tour-view" role="tabpanel" aria-labelledby="ax-tab-{first[0]}">
        <figure class="ax-shot"><figcaption><b>AXIS</b><span class="ax-tour-name">{t(first[1])}</span></figcaption>
          <a href="{img(first[0])}" target="_blank" rel="noopener" aria-label="{t(AX.ENLARGE)}"><img src="{img(first[0])}" alt="{t(first[1])}" width="1600" height="1000" loading="lazy"></a></figure>
        <p class="ax-tour-line">{t(first[2])}</p>
      </div>
    </div>
    <p class="ax-demo-note reveal">{t(AX.SHOT_NOTE)}</p>
    <div class="ax-more reveal">
      <h3>{t(AX.MORE_HEAD)}</h3>
      <ul>{more}</ul>
    </div>
  </div>
</section>

<section class="section ax-eco-sec" data-cue="Q5" data-cue-name="{t(AX.Q5_NAME)}">
  <div class="wrap">
    {cue_head('Q5', t(AX.Q5_NAME), 'ARGUS Systems')}
    <div class="intro-line">
      <h2 class="title reveal">{t(AX.Q5_TITLE)}</h2>
      <p class="lead reveal">{t(AX.Q5_LEAD)}</p>
    </div>
    <div class="ax-eco reveal">
      <ol class="ax-phases">{phases}</ol>
      <div class="ax-eco-axis"><img src="assets/img/argus/axis.png" alt="AXIS" width="900" height="302" loading="lazy"><span>{t(AX.AXIS_SPAN)}</span></div>
      <ul class="ax-does">{does}</ul>
      {eco}
      <div class="ax-eco-heimdall" style="--n:{len(AX.ECO)}"><b>{AX.ECO_HEIMDALL[0]}</b><span>{t(AX.ECO_HEIMDALL[1])}</span></div>
    </div>
    <p class="ax-eco-note reveal">{t(AX.ECO_NOTE)} <a href="argus.html">{t(AX.ECO_ALL)}</a></p>
  </div>
</section>

<section class="section ax-faq" data-cue="Q6" data-cue-name="{t(AX.FAQ_NAME)}">
  <div class="wrap">
    {cue_head('Q6', t(AX.FAQ_NAME))}
    <h2 class="title reveal">{t(AX.FAQ_TITLE)}</h2>
    <div class="faq">{faq_items}</div>
  </div>
</section>

<section class="section tp-beta ax-demo" id="demo" data-cue="Q7" data-cue-name="{t(AX.Q6_NAME)}">
  <div class="wrap">
    <span id="beta"></span>
    {cue_head('Q7', t(AX.Q6_NAME), t(AX.Q6_TC))}
    <div class="tp-beta-grid">
      <div class="reveal">
        <h2 class="title">{t(AX.Q6_TITLE)}</h2>
        <p class="lead">{t(AX.Q6_LEAD)}</p>
        <ol class="tp-steps">{steps}</ol>
        <p class="tp-alt">{t(AX.ALT[0])} <a href="{WHATSAPP}?text={quote(t(AX.WA_TEXT))}" target="_blank" rel="noopener">WhatsApp</a> {t(AX.ALT[1])} <a href="mailto:{MAIL}?subject={quote('Demo ARGUS AXIS')}">{t(AX.ALT[2])}</a>.</p>
        <p class="tp-alt">{t(AX.LOGIN[0])} <a href="{AXIS_APP}" rel="noopener">{t(AX.LOGIN[1])}</a>.</p>
      </div>
      <form class="beta-form ax-form reveal" data-tool="AXIS" action="https://formsubmit.co/{MAIL}" method="POST" data-sending="{t(f_['sending'])}" data-done="{done}" data-fail="{t(f_['fail'])}" data-fail-link="{t(f_['fail_link'])}" data-fail-tail="{t(f_['fail_tail'])}" data-subject="{t(f_['subject'])}">
        <input type="hidden" name="_subject" value="{t(f_['subject'])}">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="Tool" value="AXIS demo">
        <input type="text" name="_honey" class="visually-hidden" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="bf-row">
          <label><span>{t(f_['name'])}</span><input name="Naam" required autocomplete="name"></label>
          <label><span>{t(f_['company'])}</span><input name="Bedrijf" required autocomplete="organization"></label>
        </div>
        <div class="bf-row">
          <label><span>{t(f_['mail'])}</span><input type="email" name="email" required autocomplete="email"></label>
          <label><span>{t(f_['phone'])} {opt}</span><input type="tel" name="Telefoon" autocomplete="tel"></label>
        </div>
        <div class="bf-row">
          <label><span>{t(f_['now'])}</span><select name="Werkt nu met" required><option value="" disabled selected>{t(f_['pick'])}</option>{now_opts}</select></label>
          <label><span>{t(f_['size'])}</span><select name="Grootte" required><option value="" disabled selected>{t(f_['pick'])}</option>{size_opts}</select></label>
        </div>
        <label><span>{t(f_['want'])} {opt}</span><input name="Wil zien" placeholder="{t(f_['want_ph'])}"></label>
        <label class="bf-ok"><input type="checkbox" name="Akkoord" value="ja" required><span>{t(f_['ok'])} (<a href="privacy.html">{t(f_['privacy'])}</a>).</span></label>
        <button class="btn fill" type="submit">{t(f_['send'])}</button>
        <p class="bf-msg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

{tool_more(idx, 'Q8')}
<div id="contact"></div>
</main>
{footer(chr(10) + '<script src="assets/js/argus.js?v=' + ver('assets/js/argus.js') + '"></script>' + chr(10) + '<script src="assets/js/axis.js?v=' + ver('assets/js/axis.js') + '" defer></script>')}'''


# ---------------------------------------------------------------- ARGUS roadmap en changelog
from src.argus_log import ARGUS_LOG, ROADMAP_STAGE_OF
ROADMAP_PAGE = 'argus-roadmap.html'


def argus_roadmap():
    import datetime as _dt
    stages = [T('Concept', 'Concept'), T('Ontwikkeling', 'Development'), 'Test', 'Live testing', T('Beta · open', 'Beta · open'), 'Release']
    by = {k: [] for k in range(len(stages))}
    names = {}
    for t in ARGUS_TOOLS:
        key, name, img, status = t[0], t[1], t[2], t[3]
        names[key] = name
        by[ROADMAP_STAGE_OF.get(key, 1)].append((key, name, img, status))
    cols = ''
    for i, st in enumerate(stages):
        items = ''.join(f'''<a class="rm-tool" href="{TOOL_PAGE[k][0]}"><img src="assets/img/argus/{img}" alt="" loading="lazy"><span><b>{n}</b><small>{status}</small></span></a>'''
                        for k, n, img, status in by[i])
        if not items:
            items = f'<p class="rm-empty">{T("Nog niets. Binnenkort.", "Nothing yet. Soon.")}</p>'
        cols += f'''
      <div class="rm-col{' has' if by[i] else ''}"><div class="rm-st"><span>{i + 1:02d}</span>{st}</div>{items}</div>'''
    def fmt(d):
        dt = _dt.date.fromisoformat(d)
        maand = (['jan', 'feb', 'mrt', 'apr', 'mei', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'] if LANG != 'en'
                 else ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])[dt.month - 1]
        return f'{dt.day} {maand} {dt.year}'
    log = ''.join(f'''
      <li class="reveal"><time datetime="{d}">{fmt(d)}</time><a class="cl-tool" href="{TOOL_PAGE[k][0]}">{names.get(k, k.upper())}</a><p>{T(nl, en)}</p></li>'''
                  for d, k, nl, en in ARGUS_LOG)
    title = T('ARGUS roadmap en updates | ARGUS Systems', 'ARGUS roadmap and updates | ARGUS Systems')
    desc = T('Waar staat elke ARGUS-tool nu, van concept tot beta, en wat is er nieuw. CHRONOS, AXIS, METRON, HOROS, BIFROST en meer.',
             'Where every ARGUS tool stands, from concept to beta, and what is new. CHRONOS, AXIS, METRON, HOROS, BIFROST and more.')
    return f'''{head(title, desc, 'assets/img/argus/argus-systems.png', 'assets/img/argus/favicon.png', [ORG, crumbs(('ARGUS Systems', 'argus.html'), ('Roadmap', ROADMAP_PAGE))])}
<body class="argus-page tool-page tp-gold roadmap-page">
{header(ROADMAP_PAGE)}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Roadmap">
  <div class="wrap">
    <nav class="tp-crumbs reveal" aria-label="{T('Kruimelpad', 'Breadcrumb')}"><a href="argus.html">ARGUS Systems</a><span>/</span><b>Roadmap</b></nav>
    {cue_head('Q1', 'Roadmap', f'{len(ARGUS_TOOLS)} tools')}
    <div class="intro-line">
      <h1 class="title reveal">{T('Van idee<br>tot <em>in het veld.</em>', 'From idea<br>to <em>the field.</em>')}</h1>
      <p class="lead reveal">{T('Elke ARGUS-tool begint op de vloer, bij een probleem tijdens een show. Hier zie je waar elke tool nu staat.',
                                'Every ARGUS tool starts on the floor, with a problem during a show. Here you see where each tool stands now.')}</p>
    </div>
    <div class="rm-board reveal">{cols}
    </div>
  </div>
</section>
<section class="section" style="padding-top:0" data-cue="Q2" data-cue-name="Updates">
  <div class="wrap">
    {cue_head('Q2', T('Updates', 'Updates'), T('Nieuwste eerst', 'Newest first'))}
    <ol class="changelog">{log}
    </ol>
    <div class="tp-ctas reveal" style="margin-top:40px"><a class="btn fill" href="{METRON_BETA}">{T('Meld je aan voor de METRON beta', 'Join the METRON beta')}</a><a class="link-arrow" href="argus.html">{T('Terug naar ARGUS Systems', 'Back to ARGUS Systems')}</a></div>
  </div>
</section>
<div id="contact"></div>
</main>
{footer(chr(10) + '<script src="assets/js/argus.js?v=' + ver('assets/js/argus.js') + '"></script>')}'''


# ---------------------------------------------------------------- Agenda
from src.agenda import AGENDA
AGENDA_PAGE = 'agenda.html'


def agenda():
    import datetime as _dt
    today = _dt.date.today().isoformat()
    up = sorted([a for a in AGENDA if (a[1] or a[0]) >= today], key=lambda a: a[0])
    mnd = (['jan', 'feb', 'mrt', 'apr', 'mei', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'] if LANG != 'en'
           else ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    def d(iso):
        x = _dt.date.fromisoformat(iso)
        return f'<b>{x.day:02d}</b><span>{mnd[x.month - 1]} {x.year}</span>'
    rows = ''.join(f'''
      <li class="ag-row reveal" data-end="{end or start}"><div class="ag-d">{d(start)}{f'<i>→ {_dt.date.fromisoformat(end).day} {mnd[_dt.date.fromisoformat(end).month - 1]}</i>' if end else ''}</div>
        <div class="ag-n"><h3>{name}</h3><span>{place}</span></div><div class="ag-r">{role}{f'<small>{who}</small>' if who else ''}</div></li>''' for start, end, name, place, role, who in up)
    empty = f'''<div class="ag-empty reveal"><span class="standby-line">Standby</span><p>{T('Nieuwe shows worden hier binnenkort aangekondigd. Volg <a href="' + INSTA + '" target="_blank" rel="noopener">@matrix.eil</a> voor wat er nu speelt.',
        'New shows will be announced here soon. Follow <a href="' + INSTA + '" target="_blank" rel="noopener">@matrix.eil</a> for what is on now.')}</p></div>'''
    recent = [r for r in SHOWLOG if r[0] == max(x[0] for x in SHOWLOG)][-6:][::-1]
    rec = ''.join(f'<li><span class="ag-y">{y}</span><b>{n}</b><span>{r}</span></li>' for y, n, r, c, slug in recent)
    title = T('Agenda: aankomende shows | MATRIX E.I.L.', 'Calendar: upcoming shows | MATRIX E.I.L.')
    desc = T('Waar draait MATRIX E.I.L. binnenkort? Aankomende festivals en evenementen waar we licht, visuals of LED verzorgen.',
             'Where is MATRIX E.I.L. running next? Upcoming festivals and events where we handle lighting, visuals or LED.')
    ev_ld = [{'@context': 'https://schema.org', '@type': 'Event', 'name': name, 'startDate': start, 'endDate': end or start,
              'location': {'@type': 'Place', 'name': place, 'address': place}, 'eventStatus': 'https://schema.org/EventScheduled'} for start, end, name, place, role, who in up]
    return f'''{head(title, desc, ld=[ORG, crumbs(('Agenda', AGENDA_PAGE))] + ev_ld)}
<body class="page-svc agenda-page">
{header(AGENDA_PAGE)}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Agenda">
  <div class="wrap">
    {cue_head('Q1', T('Agenda', 'Calendar'), T(f'{len(up)} aankomend', f'{len(up)} upcoming'))}
    <div class="intro-line">
      <h1 class="title reveal">{T('Volgende<br><em>cue.</em>', 'Next<br><em>cue.</em>')}</h1>
      <p class="lead reveal">{T('Hier draaien we binnenkort. Kom kijken, of plan je eigen show met ons.', 'This is where we run next. Come and see, or plan your own show with us.')}</p>
    </div>
    {f'<ol class="ag-list">{rows}</ol>' if up else empty}
  </div>
</section>
<section class="section" style="padding-top:0" data-cue="Q2" data-cue-name="{T('Laatst gedraaid', 'Recently')}">
  <div class="wrap">
    {cue_head('Q2', T('Laatst gedraaid', 'Recently run'), max(x[0] for x in SHOWLOG))}
    <ul class="ag-recent reveal">{rec}</ul>
    <a class="link-arrow reveal" href="projecten.html#showlog">{T('Volledige showlog', 'Full show log')}</a>
  </div>
</section>
{contact_block('Q3')}
</main>
<script>document.querySelectorAll('.ag-row').forEach(function(r){{if(r.dataset.end<new Date().toISOString().slice(0,10))r.remove();}});</script>
{footer()}'''


# ---------------------------------------------------------------- METRON download (voor toegelaten testers)
METRON_DL = 'argus-metron-download.html'
METRON_DL_FN = 'https://nxlozepwjjfxxxmcadnq.supabase.co/functions/v1/metron-download'


def metron_download():
    title = T('ARGUS Metron downloaden | ARGUS Systems', 'Download ARGUS Metron | ARGUS Systems')
    desc = T('Download ARGUS Metron voor Windows of Mac. Voor toegelaten beta-testers met een beta-key.',
             'Download ARGUS Metron for Windows or Mac. For accepted beta testers with a beta key.')
    steps = [T('Download de installer voor jouw computer.', 'Download the installer for your computer.'),
             T('Installeer en open ARGUS Metron.', 'Install and open ARGUS Metron.'),
             T('Vul je beta-key in. Die staat in de mail waarmee je bent toegelaten.', 'Enter your beta key. It is in the mail that accepted you.'),
             T('Koppel je CDJ’s of audio en je lichttafel, en draaien maar.', 'Connect your CDJs or audio and your console, and go.')]
    st = ''.join(f'<li><b>{i + 1:02d}</b><span>{x}</span></li>' for i, x in enumerate(steps))
    return f'''{head(title, desc, 'assets/img/metron/dsc04901.jpg', 'assets/img/argus/favicon.png', [ORG, crumbs(('ARGUS Systems', 'argus.html'), ('METRON', 'argus-metron.html'), ('Download', METRON_DL))])}
<body class="argus-page tool-page tp-gold metron-beta metron-dl">
{header(METRON_DL)}
<main>
<section class="mb-hero" data-cue="Q1" data-cue-name="Download">
  <div class="mb-bg" aria-hidden="true"><img src="assets/img/metron/dsc04896.jpg" alt=""></div>
  <span class="tp-ghost" aria-hidden="true">METRON</span>
  <div class="wrap">
    <div class="mb-copy">
      <nav class="tp-crumbs reveal" aria-label="{T('Kruimelpad', 'Breadcrumb')}"><a href="argus.html">ARGUS Systems</a><span>/</span><a href="argus-metron.html">METRON</a><span>/</span><b>Download</b></nav>
      <img class="mb-logo reveal" src="assets/img/argus/metron-logo.webp" alt="ARGUS Metron" width="891" height="414">
      <h1 class="reveal">{T('Download <em>METRON</em>', 'Download <em>METRON</em>')}</h1>
      <p class="lead reveal">{T('Ben je toegelaten tot de beta? Download hier de nieuwste versie. Je hebt je beta-key nodig om METRON te starten.',
                                'Accepted to the beta? Download the latest version here. You need your beta key to start METRON.')}</p>
      <div class="dl-btns reveal">
        <a class="dl-btn" href="{METRON_DL_FN}?os=windows" rel="nofollow"><span class="dl-os">Windows</span><small>64-bit · installer</small></a>
        <a class="dl-btn" href="{METRON_DL_FN}?os=mac" rel="nofollow"><span class="dl-os">Mac</span><small>Apple silicon · .dmg</small></a>
      </div>
      <p class="tp-alt reveal">{T('Altijd de nieuwste versie. METRON werkt zichzelf daarna bij.', 'Always the latest version. METRON updates itself after that.')}</p>
    </div>
  </div>
</section>
<section class="section" data-cue="Q2" data-cue-name="{T('Zo begin je', 'Getting started')}">
  <div class="wrap">
    {cue_head('Q2', T('Zo begin je', 'Getting started'), '4 ' + T('stappen', 'steps'))}
    <ol class="tp-steps dl-steps reveal">{st}</ol>
    <div class="dl-nokey reveal">
      <h2 class="title">{T('Nog geen<br><em>beta-key?</em>', 'No beta key<br><em>yet?</em>')}</h2>
      <p>{T('De beta is bewust klein. Meld je aan, dan bekijken we je aanmelding persoonlijk.', 'The beta is kept small on purpose. Sign up and we will review it personally.')}</p>
      <div class="tp-ctas"><a class="btn fill" href="{METRON_BETA}">{T('Meld je aan voor de beta', 'Join the beta')}</a>
      <a class="link-arrow" href="{WHATSAPP}" target="_blank" rel="noopener">{T('Hulp nodig? WhatsApp', 'Need help? WhatsApp')}</a></div>
    </div>
  </div>
</section>
<div id="contact"></div>
</main>
{footer(chr(10) + '<script src="assets/js/argus.js?v=' + ver('assets/js/argus.js') + '"></script>')}'''


VOLKOV_PAGE = 'argus-volkov.html'
VOLKOV_APK = 'downloads/ARGUS-Volkov.apk'  # getekende APK, sleutel in projectbestanden volkov-signing
VOLKOV_WEB = 'https://fenno03-web.github.io/argus-volkov/'
VOLKOV_IOS = ''  # App Store-link zodra de app live staat


def volkov_page():
    title = T('ARGUS Volkov · live teamkaart voor airsoft | ARGUS Systems', 'ARGUS Volkov · live team map for airsoft | ARGUS Systems', 'ARGUS Volkov · Live-Teamkarte für Airsoft | ARGUS Systems')
    desc = T('ARGUS Volkov is een gratis live teamkaart voor airsoft en milsim. Zie je squad live op de kaart, zet markers, stuur alerts en meld GERAAKT. Voor Android, iPhone en in de browser.',
             'ARGUS Volkov is a free live team map for airsoft and milsim. See your squad live on the map, drop markers, send alerts and call HIT. For Android, iPhone and in the browser.', 'ARGUS Volkov ist eine kostenlose Live-Teamkarte für Airsoft und Milsim. Sieh deinen Squad live auf der Karte, setz Marker, schick Alerts und melde GETROFFEN. Für Android, iPhone und im Browser.')
    ld = [ORG, crumbs(('ARGUS Systems', 'argus.html'), ('VOLKOV', VOLKOV_PAGE)),
          {'@context': 'https://schema.org', '@type': 'MobileApplication', 'name': 'ARGUS Volkov', 'operatingSystem': 'Android, iOS, Web',
           'applicationCategory': 'SportsApplication', 'description': desc, 'publisher': {'@id': BASE + '#matrix'},
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
           'url': BASE + VOLKOV_PAGE, 'image': BASE + 'assets/img/argus/volkov-icon.png'}]
    ios_btn = (f'<a class="dl-btn" href="{VOLKOV_IOS}" target="_blank" rel="noopener"><span class="dl-os">iPhone</span><small>App Store</small></a>' if VOLKOV_IOS else
               f'<a class="dl-btn vk-soon" href="#iphone"><span class="dl-os">iPhone</span><small>{T("App Store · binnenkort", "App Store · coming soon", 'App Store · demnächst')}</small></a>')
    steps = [T('Installeer de app, of open de web-versie in je browser.', 'Install the app, or open the web version in your browser.', 'Installiere die App oder öffne die Web-Version in deinem Browser.'),
             T('Eén persoon maakt een spel aan en kiest de kanten, bijvoorbeeld geel en rood. Elke kant krijgt een eigen codewoord.', 'One person creates a game and sets up the sides, for example yellow and red. Each side gets its own codeword.', 'Eine Person erstellt ein Spiel und legt die Seiten fest, zum Beispiel Gelb und Rot. Jede Seite bekommt ein eigenes Codewort.'),
             T('Spelers doen mee met de spelcode of door de QR-code te scannen, kiezen hun kant en vullen het codewoord in.', 'Players join with the game code or by scanning the QR code, pick their side and enter the codeword.', 'Spieler treten mit dem Spielcode oder per QR-Code bei, wählen ihre Seite und geben das Codewort ein.'),
             T('Telefoon in je zak en spelen. Je kant ziet je live op de kaart, de tegenpartij nooit.', 'Phone in your pocket and play. Your side sees you live on the map, the other side never does.', 'Handy in die Tasche und spielen. Deine Seite sieht dich live auf der Karte, die Gegenseite nie.')]
    st = ''.join(f'<li><b>{i + 1:02d}</b><span>{x}</span></li>' for i, x in enumerate(steps))
    feats = [(T('Live posities', 'Live positions', 'Live-Positionen'), T('Je squad en je hele kant live op satelliet of kaart, met kijkrichting, batterij en laatst gezien.', 'Your squad and your whole side live on satellite or map, with heading, battery and last seen.', 'Dein Squad und deine ganze Seite live auf Satellit oder Karte, mit Blickrichtung, Akku und zuletzt gesehen.')),
             (T('Kanten en squads', 'Sides and squads', 'Seiten und Squads'), T('Elke kant ziet alleen zichzelf. Squads binnen een kant krijgen een eigen kleur.', 'Each side only sees itself. Squads within a side get their own colour.', 'Jede Seite sieht nur sich selbst. Squads innerhalb einer Seite bekommen eine eigene Farbe.')),
             (T('Markers en zones', 'Markers and zones', 'Marker und Zonen'), T('Vijand, objective, vlag, rally, medic, gevaar of basis. Teken lijnen, zones en no-go-gebieden.', 'Enemy, objective, flag, rally, medic, danger or base. Draw lines, zones and no-go areas.', 'Feind, Objective, Flagge, Rally, Medic, Gefahr oder Basis. Zeichne Linien, Zonen und No-Go-Bereiche.')),
             (T('Alerts en chat', 'Alerts and chat', 'Alerts und Chat'), T('Snelle alerts met trilling en gesproken melding, en chat met iedereen of alleen je squad.', 'Quick alerts with vibration and spoken callouts, and chat with everyone or just your squad.', 'Schnelle Alerts mit Vibration und Sprachansage, und Chat mit allen oder nur deinem Squad.')),
             (T('GERAAKT / RESPAWN', 'HIT / RESPAWN', 'GETROFFEN / RESPAWN'), T('Eén druk op de knop en je team weet dat je eruit ligt, en wanneer je terug bent.', 'One tap and your team knows you are out, and when you are back.', 'Ein Druck auf den Knopf und dein Team weiß, dass du raus bist, und wann du wieder da bist.')),
             (T('Veldkaarten', 'Field maps', 'Feldkarten'), T('Leg de plattegrond van het veld over de satellietkaart, of upload je eigen veldkaart.', 'Lay the field plan over the satellite map, or upload your own field map.', 'Leg den Plan des Spielfelds über die Satellitenkarte oder lade deine eigene Feldkarte hoch.')),
             (T('Replay', 'Replay'), T('Na afloop het hele spel terugkijken als timelapse.', 'Watch the whole game back as a timelapse afterwards.', 'Nach dem Spiel das ganze Spiel als Zeitraffer noch einmal ansehen.')),
             (T('Nachtmodus', 'Night mode', 'Nachtmodus'), T('Rood scherm dat je ogen en je positie niet verraadt. Nederlands en Engels.', 'Red screen that keeps your night vision and doesn’t give you away. Dutch and English.', 'Roter Bildschirm, der deine Augen schont und deine Position nicht verrät. Niederländisch und Englisch.'))]
    fh = ''.join(f'<li class="reveal"><b>{a}</b><span>{b}</span></li>' for a, b in feats)
    faq = [(T('Wat kost Volkov?', 'What does Volkov cost?', 'Was kostet Volkov?'), T('Niks. Volkov is gratis. Later komt er mogelijk een betaalde modus voor organisatoren en velden.', 'Nothing. Volkov is free. A paid mode for organisers and fields may follow later.', 'Nichts. Volkov ist kostenlos. Später kommt eventuell ein kostenpflichtiger Modus für Veranstalter und Spielfelder.')),
           (T('Kan de tegenpartij mij zien?', 'Can the other side see me?', 'Kann die Gegenseite mich sehen?'), T('Nee. Posities, markers en chat zijn alleen zichtbaar voor je eigen kant. Zonder het codewoord kom je er niet in.', 'No. Positions, markers and chat are only visible to your own side. Without the codeword you can’t get in.', 'Nein. Positionen, Marker und Chat sind nur für deine eigene Seite sichtbar. Ohne das Codewort kommst du nicht rein.')),
           (T('Werkt het met het scherm op slot?', 'Does it work with the screen locked?', 'Funktioniert es bei gesperrtem Bildschirm?'), T('In de app voor Android en iPhone wel: je locatie blijft doorlopen met je telefoon in je zak. In de web-versie stopt de browser met delen zodra het scherm op slot gaat.', 'In the Android and iPhone app, yes: your location keeps updating with the phone in your pocket. In the web version the browser stops sharing once the screen locks.', 'In der App für Android und iPhone ja: Dein Standort wird weiter übertragen, während das Handy in der Tasche ist. In der Web-Version hört der Browser mit dem Teilen auf, sobald der Bildschirm gesperrt wird.')),
           (T('Hoeveel batterij kost het?', 'How much battery does it use?', 'Wie viel Akku braucht es?'), T('Volkov stuurt je positie alleen als je beweegt. Neem voor een hele speldag toch een powerbank mee.', 'Volkov only sends your position when you move. For a full game day, bring a power bank anyway.', 'Volkov sendet deine Position nur, wenn du dich bewegst. Nimm für einen ganzen Spieltag trotzdem eine Powerbank mit.')),
           (T('Wat gebeurt er met mijn locatie?', 'What happens to my location?', 'Was passiert mit meinem Standort?'), T('Je locatie wordt alleen gedeeld tijdens een spel waar je zelf aan meedoet, en alleen met je eigen kant. We verkopen niks en tonen geen advertenties.', 'Your location is only shared during a game you joined yourself, and only with your own side. We sell nothing and show no ads.', 'Dein Standort wird nur während eines Spiels geteilt, bei dem du selbst mitmachst, und nur mit deiner eigenen Seite. Wir verkaufen nichts und zeigen keine Werbung.'))]
    fq = ''.join(f'<details class="vk-faq reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    return f'''{head(title, desc, 'assets/img/argus/volkov-logo.png', 'assets/img/argus/favicon.png', ld)}
<body class="argus-page tool-page tp-gold metron-beta metron-dl volkov-page">
{header(VOLKOV_PAGE)}
<main>
<section class="mb-hero vk-hero" data-cue="Q1" data-cue-name="Volkov">
  <div class="mb-bg vk-bg" aria-hidden="true"></div>
  <span class="tp-ghost" aria-hidden="true">VOLKOV</span>
  <div class="wrap">
    <div class="mb-copy">
      <nav class="tp-crumbs reveal" aria-label="{T('Kruimelpad', 'Breadcrumb', 'Brotkrumen')}"><a href="argus.html">ARGUS Systems</a><span>/</span><b>VOLKOV</b></nav>
      <img class="mb-logo vk-logo reveal" src="assets/img/argus/volkov-logo.webp" alt="ARGUS Volkov" width="900" height="300">
      <h1 class="reveal">{T('Je team <em>live</em> op de kaart', 'Your team <em>live</em> on the map', 'Dein Team <em>live</em> auf der Karte')}</h1>
      <p class="lead reveal">{T('De live teamkaart voor airsoft en milsim. Zie waar je squad is, zet markers, stuur alerts en meld GERAAKT, zonder portofoon-chaos. Gratis, voor Android, iPhone en in de browser.',
                                'The live team map for airsoft and milsim. See where your squad is, drop markers, send alerts and call HIT, without radio chaos. Free, for Android, iPhone and in the browser.', 'Die Live-Teamkarte für Airsoft und Milsim. Sieh, wo dein Squad ist, setz Marker, schick Alerts und melde GETROFFEN, ohne Funkchaos. Kostenlos, für Android, iPhone und im Browser.')}</p>
      <div class="dl-btns reveal" id="download">
        <a class="dl-btn" href="{VOLKOV_APK}" rel="nofollow"><span class="dl-os">Android</span><small>{T('Direct downloaden · APK', 'Direct download · APK', 'Direkt herunterladen · APK')}</small></a>
        {ios_btn}
        <a class="dl-btn" href="{VOLKOV_WEB}" target="_blank" rel="noopener"><span class="dl-os">{T('Web-versie', 'Web version', 'Web-Version')}</span><small>{T('Elke telefoon · geen installatie', 'Any phone · no install', 'Jedes Handy · keine Installation')}</small></a>
      </div>
      <p class="tp-alt reveal">{T('Altijd de nieuwste versie. Gratis, zonder advertenties.', 'Always the latest version. Free, no ads.', 'Immer die neueste Version. Kostenlos, ohne Werbung.')}</p>
    </div>
    <div class="vk-phone reveal" aria-hidden="true"><img src="assets/img/argus/volkov-icon.webp" alt="" width="420" height="420"><span>LIVE · SQUAD · 4G</span></div>
  </div>
</section>

<section class="section" data-cue="Q2" data-cue-name="{T('Zo werkt het', 'How it works', 'So funktioniert es')}">
  <div class="wrap">
    {cue_head('Q2', T('Zo werkt het', 'How it works', 'So funktioniert es'), '4 ' + T('stappen', 'steps', 'Schritte'))}
    <ol class="tp-steps dl-steps reveal">{st}</ol>
  </div>
</section>

<section class="section" data-cue="Q3" data-cue-name="{T('Functies', 'Features', 'Funktionen')}">
  <div class="wrap">
    {cue_head('Q3', T('Functies', 'Features', 'Funktionen'), T('ronde 1', 'round 1', 'Runde 1'))}
    <ul class="vk-feats">{fh}</ul>
  </div>
</section>

<section class="section" data-cue="Q4" data-cue-name="{T('Installeren', 'Installing', 'Installieren')}">
  <div class="wrap vk-install">
    {cue_head('Q4', T('Installeren', 'Installing', 'Installieren'), 'Android · iPhone')}
    <div class="vk-cols">
      <div class="reveal"><h2 class="title">Android</h2>
        <ol class="vk-list">
          <li>{T('Tik op <b>Android · APK</b> hierboven en download het bestand.', 'Tap <b>Android · APK</b> above and download the file.', 'Tippe oben auf <b>Android · APK</b> und lade die Datei herunter.')}</li>
          <li>{T('Open de download. Vraagt je telefoon om toestemming voor <b>onbekende apps</b>? Sta het toe voor je browser.', 'Open the download. If your phone asks about <b>unknown apps</b>, allow it for your browser.', 'Öffne den Download. Fragt dein Handy nach der Erlaubnis für <b>unbekannte Apps</b>? Erlaube es für deinen Browser.')}</li>
          <li>{T('Tik op Installeren en open ARGUS Volkov.', 'Tap Install and open ARGUS Volkov.', 'Tippe auf Installieren und öffne ARGUS Volkov.')}</li>
          <li>{T('Geef toestemming voor locatie en kies <b>Altijd toestaan</b>, anders stopt je positie als het scherm uit gaat.', 'Allow location and choose <b>Allow all the time</b>, otherwise your position stops when the screen turns off.', 'Erlaube den Standortzugriff und wähle <b>Immer zulassen</b>, sonst stoppt deine Position, wenn der Bildschirm ausgeht.')}</li>
        </ol>
        <p class="vk-note">{T('Updaten? Download de nieuwe APK hier en installeer hem over de oude heen. Je instellingen blijven bewaard.', 'Updating? Download the new APK here and install it over the old one. Your settings are kept.', 'Aktualisieren? Lade die neue APK hier herunter und installiere sie über die alte. Deine Einstellungen bleiben erhalten.')}</p>
      </div>
      <div class="reveal" id="iphone"><h2 class="title">iPhone</h2>
        <p>{T('Volkov komt in de App Store. Tot die tijd werkt de web-versie op elke iPhone:', 'Volkov is coming to the App Store. Until then the web version works on any iPhone:', 'Volkov kommt in den App Store. Bis dahin funktioniert die Web-Version auf jedem iPhone:')}</p>
        <ol class="vk-list">
          <li>{T('Open de <b>web-versie</b> in Safari.', 'Open the <b>web version</b> in Safari.', 'Öffne die <b>Web-Version</b> in Safari.')}</li>
          <li>{T('Tik op Delen en kies <b>Zet op beginscherm</b>.', 'Tap Share and choose <b>Add to Home Screen</b>.', 'Tippe auf Teilen und wähle <b>Zum Home-Bildschirm</b>.')}</li>
          <li>{T('Laat het scherm aan tijdens het spel, want Safari stopt je locatie als het scherm op slot gaat.', 'Keep the screen on during the game, because Safari stops your location when the screen locks.', 'Lass den Bildschirm während des Spiels an, denn Safari stoppt deinen Standort, wenn der Bildschirm gesperrt wird.')}</li>
        </ol>
      </div>
    </div>
  </div>
</section>

<section class="section" data-cue="Q5" data-cue-name="FAQ">
  <div class="wrap">
    {cue_head('Q5', T('Vragen', 'Questions', 'Fragen'), 'FAQ')}
    <div class="vk-faqs">{fq}</div>
    <div class="tp-ctas reveal" style="margin-top:30px"><a class="btn fill" href="#download">{T('Download Volkov', 'Download Volkov', 'Volkov herunterladen')}</a>
      <a class="link-arrow" href="{WHATSAPP}" target="_blank" rel="noopener">{T('Vraag of idee? WhatsApp', 'Question or idea? WhatsApp', 'Frage oder Idee? WhatsApp')}</a></div>
  </div>
</section>
<div id="contact"></div>
</main>
{footer(chr(10) + '<script src="assets/js/argus.js?v=' + ver('assets/js/argus.js') + '"></script>')}'''


# ---------------------------------------------------------------- Aftermovies
# (bestand in assets/video, titel, onderschrift, project-slug of None, credit)
FILMS = [
    ('USC Lustrum', '2026', 'usc-lustrum', 'Film: @lokinstudios', [
        ('usc-dag4', 'Dag 4 · Stelz Vriendendag'), ('usc-dag6', 'Dag 6 · Ongemengde dag'), ('usc-dag7', 'Dag 7 · Reünistendag'),
        ('usc-dag8', 'Dag 8 · Familiedag'), ('usc-dag10', 'Dag 10 · La Grande Finale')]),
    ('Carnaval Radio', '', 'carnaval-radio', '', [('carnaval-radio', 'Carnaval Radio')]),
    ('Pinkpop', 'De Stille Jan', None, '', [('pinkpop', 'Pinkpop · De Stille Jan')]),
    ('Essential Festival', '', None, '', [('essential', 'Essential Festival')]),
]
FILMS_PAGE = 'aftermovies.html'


def aftermovies():
    from src.showlog import SHOWLOG as _SL
    def role(name):
        hits = [r for y, n, r, c, slug in _SL if n.startswith(name)]
        return hits[0] if len(hits) == 1 else ''  # meerdere jaren: niet gokken welk jaar de film is
    groups = ''
    n = 0
    for title, sub, slug, credit, films in FILMS:
        cards = ''
        for f, cap in films:
            n += 1
            cards += f'''
        <button type="button" class="film" data-src="assets/video/{f}.mp4" data-title="{cap}">
          <span class="film-ph"><img src="assets/video/{f}.jpg" alt="{cap}" loading="lazy" decoding="async"><span class="film-play" aria-hidden="true"></span></span>
          <span class="film-cap"><b>{n:02d}</b>{cap}</span>
        </button>'''
        link = f'<a class="link-arrow" href="project-{slug}.html">{T("Bekijk project", "View project")}</a>' if slug else ''
        r = role(title)
        meta = ' · '.join(x for x in [sub, r] if x)
        groups += f'''
    <section class="film-group reveal">
      <header class="fg-head"><h2>{title}</h2>{f'<span class="fg-meta">{meta}</span>' if meta else ''}{f'<span class="fg-credit">{credit}</span>' if credit else ''}{link}</header>
      <div class="film-grid{' one' if len(films) == 1 else ''}">{cards}
      </div>
    </section>'''
    title = T('Aftermovies | MATRIX E.I.L.', 'Aftermovies | MATRIX E.I.L.')
    desc = T('Aftermovies en beelden van shows waar MATRIX E.I.L. het licht, de visuals of het LED draaide: USC Lustrum, Carnaval Radio, Pinkpop en Essential Festival.',
             'Aftermovies and footage from shows where MATRIX E.I.L. ran the lighting, visuals or LED: USC Lustrum, Carnaval Radio, Pinkpop and Essential Festival.')
    return f'''{head(title, desc, 'assets/video/usc-dag10.jpg', ld=[ORG, crumbs(('Aftermovies', FILMS_PAGE))])}
<body class="page-svc films-page">
{header(FILMS_PAGE)}
<main>
<section class="film-hero" data-cue="Q1" data-cue-name="Aftermovies">
  <video class="fh-bg" autoplay muted loop playsinline preload="metadata" poster="assets/img/reel-poster.jpg" aria-hidden="true"><source src="assets/video/showreel-720.mp4" media="(max-width: 900px)" type="video/mp4"><source src="assets/video/showreel.mp4" type="video/mp4"></video>
  <div class="wrap">
    {cue_head('Q1', 'Aftermovies', T(f'{n} films', f'{n} films'))}
    <h1 class="title reveal">{T('Het bestaat maar even.<br><em>Dit bleef over.</em>', 'It only lasts a moment.<br><em>This is what remained.</em>')}</h1>
    <p class="lead reveal">{T('Beelden van shows waar we het licht programmeerden en live bedienden. Klik op een film om hem met geluid te kijken.',
                              'Footage from shows where we programmed and ran the lighting live. Click a film to watch it with sound.')}</p>
  </div>
</section>
<section class="section" style="padding-top:clamp(30px,4vw,60px)" data-cue="Q2" data-cue-name="Films">
  <div class="wrap">{groups}
  </div>
</section>
{contact_block('Q3')}
</main>
<div class="film-modal" hidden role="dialog" aria-modal="true" aria-label="Film">
  <button class="fm-x" type="button" aria-label="{T('Sluiten', 'Close')}">✕</button>
  <video class="fm-v" controls playsinline preload="none"></video>
  <p class="fm-t"></p>
</div>
{footer(chr(10) + '<script src="assets/js/films.js?v=' + ver('assets/js/films.js') + '"></script>')}'''


# ---------------------------------------------------------------- METRON bèta-aanmelding
# Formulier post naar de Supabase-functie metron-apply (zie assets/js/metron-beta.js).
METRON_BETA = 'argus-metron-beta.html'
# Foto's uit het veld (assets/img/metron/). Eerste drie: METRON live naast de tafel.
METRON_FIELD = ['dsc04901', 'dsc04896', 'dsc04907', 'dsc04865']
METRON_EVENT = 'Aod òp Nuj 2026, Heerlen'
METRON_STAGE = ['dsc05033', 'dsc04575', 'dsc04881', 'dsc04594', 'dsc04585', 'dsc04649', 'dsc04524', 'dsc04617', 'dsc04570']


def T(nl, en, de=None):
    """Tekst in de taal van de pagina die nu gebouwd wordt (voor nieuwe pagina's).
    Zonder Duitse tekst krijgt de Duitse pagina de Nederlandse, die daarna via SEG_DE wordt vertaald."""
    if LANG == 'en':
        return en
    return de if LANG == 'de' and de else nl


def metron_gallery(files, cls=''):
    alt = T('METRON in het veld', 'METRON in the field') + ' · ' + METRON_EVENT
    figs = ''.join(f'<figure class="mg-i{" wide" if i == 0 else ""}"><img src="assets/img/metron/{f}.jpg" alt="{alt}, {T("foto", "photo")} {i + 1}" loading="lazy" decoding="async"></figure>'
                   for i, f in enumerate(files))
    return f'<div class="gallery mg {cls} reveal">{figs}</div>' + metron_credit()


def metron_credit():
    return f'<p class="mg-cap reveal"><b>{METRON_EVENT}</b><span>{T("Foto’s: MATRIX E.I.L.", "Photos: MATRIX E.I.L.")}</span></p>'


def metron_beta():
    roles = [('LD', 'LD'), ('VJ', 'VJ'), ('DJ', 'DJ'), ('Productie', T('Productie', 'Production')), ('Anders', T('Anders', 'Other'))]
    role_opts = ''.join(f'<option value="{v}">{l}</option>' for v, l in roles)
    consoles = ''.join(f'<option value="{c}">' for c in ['grandMA3', 'grandMA3 onPC', 'grandMA2', 'Infinity Chimp', 'ChamSys MagicQ', 'Avolites', 'Onyx', T('Anders', 'Other')])
    gear = ''.join(f'<option value="{c}">' for c in ['CDJ-3000', 'CDJ-3000X', 'CDJ-2000NXS2', 'XDJ-XZ', 'Opus Quad', T('Alleen audio', 'Audio only')])
    chips = ''.join(f'<li>{c}</li>' for c in ['Pioneer CDJ / Pro DJ Link', T('Audio-analyse', 'Audio analysis'), 'grandMA3', 'Infinity Chimp',
                                               T('Frases &amp; drops', 'Phrases &amp; drops'), 'Ableton Link', 'MIDI', 'OSC', 'Windows', 'Mac'])
    title = T('ARGUS Metron beta · meld je aan | MATRIX E.I.L.', 'ARGUS Metron beta · sign up | MATRIX E.I.L.')
    meta = T('Meld je aan voor de beta van ARGUS Metron: het tempo van de DJ (Pioneer CDJ’s of audio) automatisch naar je grandMA3 of Chimp, met frases en drops, Ableton Link, MIDI en OSC. Voor Windows en Mac.',
             'Sign up for the ARGUS Metron beta: the DJ’s tempo (Pioneer CDJs or audio) straight to your grandMA3 or Chimp, with phrases and drops, Ableton Link, MIDI and OSC. For Windows and Mac.')
    ld = [ORG, crumbs(('ARGUS Systems', 'argus.html'), ('METRON', 'argus-metron.html'), ('Beta', METRON_BETA)),
          {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'ARGUS Metron', 'operatingSystem': 'Windows, macOS',
           'applicationCategory': 'MultimediaApplication', 'description': meta, 'publisher': {'@id': BASE + '#matrix'},
           'url': BASE + METRON_BETA, 'image': BASE + 'assets/img/argus/metron.jpg'}]
    opt = f'<em>{T("optioneel", "optional")}</em>'
    return f'''{head(title, meta, 'assets/img/metron/dsc04901.jpg', 'assets/img/argus/favicon.png', ld)}
<body class="argus-page tool-page tp-gold metron-beta">
{header(METRON_BETA)}
<main>
<section class="mb-hero" data-cue="Q1" data-cue-name="Metron beta">
  <div class="mb-bg" aria-hidden="true"><img src="assets/img/metron/dsc04901.jpg" alt=""></div>
  <span class="tp-ghost" aria-hidden="true">METRON</span>
  <div class="wrap">
    <div class="mb-copy">
      <nav class="tp-crumbs reveal" aria-label="{T('Kruimelpad', 'Breadcrumb')}"><a href="argus.html">ARGUS Systems</a><span>/</span><a href="argus-metron.html">METRON</a><span>/</span><b>Beta</b></nav>
      <img class="mb-logo reveal" src="assets/img/argus/metron-logo.webp" alt="ARGUS Metron" width="891" height="414">
      <h1 class="reveal">ARGUS Metron <em>beta</em></h1>
      <p class="lead reveal">{T('Het tempo van de DJ, automatisch in je lichttafel. METRON leest de Pioneer CDJ’s via Pro DJ Link of luistert naar de audio, en stuurt de BPM rechtstreeks naar je grandMA3 of Chimp. Je ziet frases en drops aankomen, en koppelt verder via Ableton Link, MIDI en OSC. Voor Windows en Mac.',
                                  'The DJ’s tempo, straight into your lighting console. METRON reads the Pioneer CDJs over Pro DJ Link or listens to the audio, and sends the BPM directly to your grandMA3 or Chimp. You see phrases and drops coming, and connect further with Ableton Link, MIDI and OSC. For Windows and Mac.')}</p>
      <ul class="mb-chips reveal">{chips}</ul>
      <div class="tp-ctas reveal"><a class="btn fill" href="#aanmelden">{T('Meld je aan', 'Sign up')}</a><a class="link-arrow" href="argus-metron.html">{T('Meer over METRON', 'More about METRON')}</a></div>
    </div>
    <div class="mb-bpm reveal" aria-hidden="true"><span class="mb-bpm-v">150.0</span><small>BPM · Pro DJ Link</small><div class="beats"><i></i><i></i><i></i><i></i></div></div>
  </div>
</section>

<section class="section mb-field" data-cue="Q2" data-cue-name="{T('In het veld', 'In the field')}">
  <div class="wrap">
    {cue_head('Q2', T('In het veld', 'In the field'), 'Aod òp Nuj · Heerlen')}
    <div class="intro-line">
      <h2 class="title reveal">{T('Getest waar<br>het <em>telt.</em>', 'Tested where<br>it <em>counts.</em>')}</h2>
      <p class="lead reveal">{T('METRON draait al naast de tafel op echte shows: het tempo groot in beeld, de lichttafel volgt vanzelf. De beta brengt die versie naar jouw productie.',
                                'METRON already runs next to the desk at real shows: the tempo big on screen, the console follows by itself. The beta brings that version to your production.')}</p>
    </div>
    {metron_gallery(METRON_FIELD + METRON_STAGE[:5])}
  </div>
</section>

<section class="section tp-beta mb-apply" id="aanmelden" data-cue="Q3" data-cue-name="{T('Aanmelden', 'Sign up')}">
  <div class="wrap">
    {cue_head('Q3', T('Aanmelden', 'Sign up'), T('Testers gezocht', 'Testers wanted'))}
    <div class="tp-beta-grid">
      <div class="reveal">
        <h2 class="title">{T('Test METRON<br><em>als eerste.</em>', 'Test METRON<br><em>first.</em>')}</h2>
        <ol class="tp-steps">
          <li><b>01</b><span>{T('Meld je aan met dit formulier.', 'Sign up with this form.')}</span></li>
          <li><b>02</b><span>{T('Je krijgt meteen een bevestiging per mail. We bekijken elke aanmelding persoonlijk.', 'You get a confirmation by email right away. We review every sign-up personally.')}</span></li>
          <li><b>03</b><span>{T('Word je toegelaten, dan krijg je je beta-key en de download voor Windows of Mac.', 'If you are accepted, you get your beta key and the download for Windows or Mac.')}</span></li>
        </ol>
        <p class="tp-alt">{T('Vragen?', 'Questions?')} <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a> {T('of', 'or')} <a href="mailto:{MAIL}?subject=ARGUS%20Metron%20beta">{T('mail', 'email')}</a>.</p>
        <p class="tp-alt">{T('Al toegelaten?', 'Already accepted?')} <a href="{METRON_DL}">{T('Download METRON', 'Download METRON')}</a>.</p>
      </div>
      <div class="mb-formwrap reveal">
      <form class="beta-form mb-form" data-tool="METRON" data-lang="{LANG}" novalidate>
        <div class="mb-hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="bf-row">
          <label><span>{T('Naam', 'Name')}</span><input name="name" required minlength="2" maxlength="120" autocomplete="name"></label>
          <label><span>{T('E-mail', 'Email')}</span><input type="email" name="email" required maxlength="200" autocomplete="email"></label>
        </div>
        <div class="bf-row">
          <label><span>{T('Bedrijf', 'Company')} {opt}</span><input name="company" maxlength="160" autocomplete="organization"></label>
          <label><span>{T('Wat doe je?', 'What do you do?')}</span><select name="role"><option value="" selected>{T('Kies', 'Choose')}</option>{role_opts}</select></label>
        </div>
        <div class="bf-row">
          <label><span>{T('Lichttafel', 'Lighting console')}</span><input name="console" list="mb-consoles" maxlength="160" placeholder="{T('bijv. grandMA3, Chimp, anders', 'e.g. grandMA3, Chimp, other')}"></label>
          <label><span>{T('DJ-apparatuur', 'DJ gear')}</span><input name="dj_gear" list="mb-gear" maxlength="200" placeholder="{T('bijv. CDJ-3000, CDJ-2000NXS2', 'e.g. CDJ-3000, CDJ-2000NXS2')}"></label>
        </div>
        <datalist id="mb-consoles">{consoles}</datalist><datalist id="mb-gear">{gear}</datalist>
        <div class="bf-row">
          <fieldset class="mb-os"><legend>{T('Computer', 'Computer')}</legend><label><input type="radio" name="os" value="Windows"><span>Windows</span></label><label><input type="radio" name="os" value="Mac"><span>Mac</span></label></fieldset>
          <label><span>{T('Land', 'Country')}</span><input name="country" maxlength="80" autocomplete="country-name" placeholder="{T('bijv. Nederland', 'e.g. Netherlands')}"></label>
        </div>
        <label><span>{T('Waarom wil je testen?', 'Why do you want to test?')}</span><textarea name="motivation" rows="4" maxlength="2000" placeholder="{T('Wat voor shows doe je, en wat moet METRON voor je oplossen?', 'What kind of shows do you do, and what should METRON solve for you?')}"></textarea><small class="mb-count" aria-live="off">0 / 2000</small></label>
        <label><span>{T('Hoe ken je ons?', 'How did you hear about us?')} {opt}</span><input name="source" maxlength="120"></label>
        <label class="bf-ok"><input type="checkbox" name="consent" value="1" required><span>{T('Ik ga akkoord dat ARGUS mijn gegevens gebruikt om mijn aanmelding te beoordelen en contact op te nemen.', 'I agree that ARGUS uses my details to review my sign-up and to get in touch.')} (<a href="privacy.html">privacy</a>)</span></label>
        <p class="mb-disc"><b>{T('Let op', 'Please note')}</b>{T('De beta is bewust klein. We bekijken elke aanmelding persoonlijk, dus niet iedereen krijgt (meteen) toegang. Het is beta-software: gebruik het niet als enige sturing in een show zonder back-up.',
                                                                'The beta is kept small on purpose. We review every sign-up personally, so not everyone gets access (right away). This is beta software: do not use it as the only control in a show without a backup.')}</p>
        <button class="btn fill" type="submit">{T('Verstuur aanmelding', 'Send sign-up')}</button>
        <p class="bf-msg" role="alert" aria-live="assertive"></p>
      </form>
      <div class="mb-thanks" hidden tabindex="-1">
        <span class="mb-check" aria-hidden="true"></span>
        <h3>{T('Je aanmelding is binnen.', 'Your sign-up is in.')}</h3>
        <p>{T('Je krijgt een bevestiging per mail; word je toegelaten, dan krijg je je beta-key en de download.', 'You will get a confirmation by email; if you are accepted, you will get your beta key and the download.')}</p>
        <a class="link-arrow" href="argus.html">{T('Terug naar ARGUS Systems', 'Back to ARGUS Systems')}</a>
      </div>
      </div>
    </div>
  </div>
</section>

<section class="section mb-more" data-cue="Q4" data-cue-name="{T('Uit de show', 'From the show')}">
  <div class="wrap">
    {cue_head('Q4', T('Uit de show', 'From the show'), 'ARGUS · METRON')}
    {metron_strip(METRON_STAGE[5:])}
  </div>
</section>
<div id="contact"></div>
</main>
{footer(chr(10) + '<script src="assets/js/argus.js?v=' + ver('assets/js/argus.js') + '"></script>' + chr(10) + '<script src="assets/js/metron-beta.js?v=' + ver('assets/js/metron-beta.js') + '"></script>')}'''


def metron_strip(files):
    """Losse fotostrook (zonder lightbox-groep), voor onder aan de pagina's."""
    alt = T('Show met METRON naast de lichttafel', 'Show with METRON next to the lighting desk') + ' · ' + METRON_EVENT
    return '<div class="mb-strip reveal">' + ''.join(f'<img src="assets/img/metron/{f}.jpg" alt="{alt}" loading="lazy" decoding="async">' for f in files) + '</div>' + metron_credit()


def metron_cta():
    """Op de METRON-pagina: in plaats van het algemene formulier een verwijzing naar de beta-aanmeldpagina."""
    return f'''<div class="mb-cta beta-form reveal" data-tool="METRON">
        <img src="assets/img/metron/dsc04896.jpg" alt="{T('METRON met 150 BPM naast de lichttafel tijdens een show', 'METRON showing 150 BPM next to the lighting desk during a show')}" loading="lazy">
        <h3>{T('De METRON beta is open.', 'The METRON beta is open.')}</h3>
        <p>{T('Pioneer CDJ’s of audio naar je grandMA3 of Chimp, met frases en drops, Ableton Link, MIDI en OSC. Voor Windows en Mac. De beta is bewust klein: we bekijken elke aanmelding persoonlijk.', 'Pioneer CDJs or audio to your grandMA3 or Chimp, with phrases and drops, Ableton Link, MIDI and OSC. For Windows and Mac. The beta is kept small on purpose: we review every sign-up personally.')}</p>
        <a class="btn fill" href="{METRON_BETA}">{T('Naar de aanmelding', 'Go to the sign-up')}</a>
      </div>'''


def metron_field_section():
    return f'''<section class="section mb-field" data-cue="Q5" data-cue-name="{T('In het veld', 'In the field')}">
  <div class="wrap">
    {cue_head('Q5', T('In het veld', 'In the field'), 'Aod òp Nuj · Heerlen')}
    <h2 class="title reveal">{T('Op de vloer,<br><em>op de beat.</em>', 'On the floor,<br><em>on the beat.</em>')}</h2>
    {metron_gallery(METRON_STAGE[:5] + METRON_FIELD)}
  </div>
</section>'''

# ---------------------------------------------------------------- Privacy
def privacy():
    return f'''{head("Privacy | MATRIX E.I.L.", "Privacyverklaring van MATRIX E.I.L.")}
<body>
{header('privacy.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Privacy">
  <div class="wrap narrow prose">
    <span class="tag"><b>§</b> Privacy</span>
    <h1>Privacy</h1>
    <p>MATRIX E.I.L. verzamelt via deze website alleen persoonsgegevens als je die zelf invult, zoals bij een bèta-aanmelding of in het contactformulier. Er worden geen tracking- of advertentiecookies gebruikt. Neem je contact op via e-mail of telefoon, dan gebruiken we je gegevens alleen om je bericht te beantwoorden.</p>
    <p>Stuur je een bericht via het contactformulier, dan worden je naam, e-mailadres, je bericht en wat je verder invult opgeslagen in onze database bij Supabase en naar ons e-mailadres gestuurd. Je krijgt zelf een bevestiging per mail. We gebruiken die gegevens alleen om je bericht te beantwoorden. Wil je dat we ze verwijderen? Mail ons.</p>
    <p>Meld je je aan als bèta-tester voor een ARGUS-tool, dan worden je naam, e-mailadres en antwoorden via de formulierdienst FormSubmit naar ons e-mailadres gestuurd. We gebruiken die gegevens alleen om contact met je op te nemen over de bèta en bewaren ze niet langer dan nodig. Wil je dat we ze verwijderen? Mail ons.</p>
    <p>Lettertypen worden geladen via Google Fonts. Daarbij wordt je IP-adres door Google verwerkt.</p>
    <p>Vragen over privacy? Mail naar <a href="mailto:{MAIL}">{MAIL}</a>.</p>
  </div>
</section>
<div id="contact"></div>
</main>
{footer()}'''


# ---------------------------------------------------------------- Diensten
STEPS = [
    ('Kennismaking', 'We bespreken je evenement: de plek, het publiek, het programma en wat je wilt dat mensen voelen.'),
    ('Ontwerp', 'Een plan voor stage, licht, visuals en LED dat past bij de ruimte, de tijd en het budget.'),
    ('Voorbereiding', 'Programmeren, content maken en afstemmen met je productie en technische partners.'),
    ('Show', 'We staan zelf achter de tafel, zodat het ontwerp op het podium ook echt zo staat.'),
]
CLIENTS = ['GTF Franzen Sound Light Vision', 'WE-AV', 'Djem LED Screens', 'Heijnens Audio - Light - Vision', 'Stod', 'Spectrum AV', 'Bongers BLG', 'T.Y.S. Productions', 'Hoedemakers.PRO', 'SL Productions', 'Cowanzo', 'ROOT Productions', 'Demo Productions']

DIENSTEN = [
    dict(slug='lichtontwerp', short='Stage- en lichtontwerp', img='proj/woeesj-stock/01.jpg', match=('design',),
         title='Stage- en lichtontwerp voor festivals en evenementen',
         seo='Stage- en lichtontwerp voor festivals | MATRIX E.I.L.',
         desc='Stage- en lichtontwerp voor festivals en evenementen. Van eerste schets tot complete rig, afgestemd op plek, publiek en muziek.',
         h1='Stage- &amp;<br><em>lichtontwerp.</em>',
         lead='Een ontwerp dat past bij de plek, het publiek en de muziek. Van eerste schets tot complete rig.',
         body=['Een vertrouwde opstelling is snel gekozen. Toch verdient iedere productie opnieuw de vraag: waarom past dit hier? We kijken naar de ruimte, de zichtlijnen, het programma en de beschikbare tijd en middelen, en vertalen dat naar een ontwerp waarin elk onderdeel een reden heeft.',
               'Omdat programmering en live operation bij ons in dezelfde hand liggen, weten we hoe een ontwerp zich straks gedraagt tijdens de show. Zo staat wat op papier is bedacht ook echt zo op het podium.'],
         points=['Concept en sfeer voor stage en licht', 'Ontwerp van de rig, afgestemd op ruimte, tijd en budget', 'Afstemming met productie en verhuurpartners', 'Programmering en bediening door hetzelfde team']),
    dict(slug='lichtprogrammeur', short='Programmering en live operation', img='proj/paul-elstak/01.jpg', match=('programming',),
         title='Lichtprogrammeur en live operator voor je show',
         seo='Lichtprogrammeur en live operator | MATRIX E.I.L.',
         desc='Een lichtprogrammeur en live operator voor festivals, clubs en evenementen. De show voorbereiden en live bedienen, zodat licht en muziek samenvallen.',
         h1='Programmering &amp;<br><em>live operation.</em>',
         lead='De show programmeren en live bedienen, zodat licht en muziek op elk moment samenvallen.',
         body=['Een goede show begint lang voordat de eerste act op het podium staat. We bereiden de show voor op de lichttafel, bouwen looks en cues op die passen bij de artiesten en het programma, en zorgen dat alles klaarstaat als de deuren opengaan.',
               'Tijdens de show staan we zelf achter de tafel. We spelen in op wat er gebeurt: op een DJ die anders draait dan gepland, op een publiek dat meer wil, op het moment dat net iets meer of juist minder vraagt.'],
         points=['Show voorbereiden en programmeren op de lichttafel', 'Live bediening tijdens de show', "Inspelen op DJ's, live acts en het publiek", 'Ingehuurd door producties en verhuurbedrijven']),
    dict(slug='vj-visuals', short='VJ en visual content', img='proj/parkcity-live/01.jpg', match=('vj', 'visual'),
         title='VJ en visuals op maat voor je podium',
         seo='VJ en visual content op maat | MATRIX E.I.L.',
         desc='Live VJ en custom visual content voor festivals en evenementen. Visuals gemaakt voor het podium, de schermen en de artiesten van jouw productie.',
         h1='VJ &amp;<br><em>visual content.</em>',
         lead='Eigen visuals en live VJ, gemaakt voor het podium en de artiesten van jouw productie.',
         body=['Een scherm kan diepte geven aan een podium, maar ook alle aandacht opeisen. Daarom maken we content die past bij de stage, het licht en de muziek, in plaats van losse clips die toevallig voorbijkomen.',
               'Live sturen we de visuals mee met de show, zodat beeld en licht samen één geheel vormen.'],
         points=['Custom visual content voor jouw schermen en stage', 'Live VJ tijdens de show', 'Beeld afgestemd op licht, muziek en artiesten', 'Content en licht uit één hand']),
    dict(slug='led-schermen', short='LED-schermen en infrastructuur', img='electrisize.jpg', match=('led',),
         title='LED-schermen en infrastructuur voor evenementen',
         seo='LED-schermen en infrastructuur voor evenementen | MATRIX E.I.L.',
         desc='Opbouw, signaal en inregelen van LED-schermen voor festivals en evenementen: LED systems, infrastructuur en setup &amp; commissioning.',
         h1='LED-schermen &amp;<br><em>infrastructuur.</em>',
         lead='LED-schermen en de techniek erachter: opbouw, signaal en inregelen.',
         body=['Achter elk scherm zit een systeem: processors, signaalverdeling, voeding en een opbouw die moet kloppen voordat er ook maar één beeld verschijnt.',
               'We helpen bij de opbouw en het inregelen van LED-systemen, zodat het beeld scherp, stabiel en op tijd staat. Ook als onderdeel van een groter team of voor een LED-leverancier.'],
         points=['LED systems en infrastructuur', 'Setup &amp; commissioning op locatie', 'Signaal en inregelen van schermen', 'Samenwerking met LED-leveranciers']),
]


def project_photos(slug, single):
    if single:
        return f'assets/img/{single}', [f'assets/img/{single}']
    return f'assets/img/proj/{slug}/cover.jpg', [f'assets/img/proj/{slug}/{f}' for f, _, _ in SETS[slug]]


def projects_for(d):
    return [p for p in PROJECTS if any(m in p[3].lower() for m in d['match'])]


def steps_html():
    return ''.join(f'''
      <li class="reveal"><span class="sn">0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>''' for i, (t, d) in enumerate(STEPS))


def dienst_cards(projects):
    out = ''
    for slug, t, meta, role, client, single in projects:
        cover, _ = project_photos(slug, single)
        out += f'''
      <a class="mini reveal" href="project-{slug}.html"><span class="mini-img rm"><img src="{cover}" alt="{t}" loading="lazy"></span><span class="mini-t"><b>{t}</b><small>{role}</small></span></a>'''
    return out


def diensten():
    rows = ''.join(f'''
    <a class="svc reveal" href="{d['slug']}.html">
      <span class="svc-no">0{i + 1}</span>
      <span class="svc-img rm"><img src="assets/img/{d['img']}" alt="{d['short']}" loading="lazy"></span>
      <span class="svc-copy"><h2>{d['short']}</h2><p>{d['lead']}</p><span class="link-arrow">Lees meer</span></span>
    </a>''' for i, d in enumerate(DIENSTEN))
    ld = [ORG, crumbs(('Diensten', 'diensten.html'))]
    return f'''{head("Diensten: lichtontwerp, programmering, VJ en LED | MATRIX E.I.L.", "MATRIX E.I.L. levert stage- en lichtontwerp, lichtprogrammering en live operation, VJ en visual content en LED-infrastructuur voor festivals en evenementen.", ld=ld)}
<body class="page-svc">
{header('diensten.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Diensten">
  <div class="wrap">
    {cue_head('Q1', 'Diensten', '4 disciplines')}
    <div class="intro-line">
      <h1 class="display reveal">Het complete<br><em>plaatje.</em></h1>
      <p class="lead reveal">Vier disciplines die samen het beeld van je evenement maken. Los in te huren, en het sterkst als één geheel.</p>
    </div>
    <div class="svc-list">{rows}
    </div>
  </div>
</section>
<section class="section" style="padding-top:0" data-cue="Q2" data-cue-name="Zo werken we">
  <div class="wrap">
    {cue_head('Q2', 'Zo werken we', 'Voor organisaties')}
    <ol class="steps">{steps_html()}
    </ol>
  </div>
</section>
{contact_block('Q3')}
</main>
{footer()}'''


def dienst_page(d):
    i = DIENSTEN.index(d)
    projs = projects_for(d)
    others = ''.join(f'<a href="{o["slug"]}.html">{o["short"]} →</a>' for o in DIENSTEN if o is not d)
    q, src = QUOTES[(i + 2) % len(QUOTES)]
    svc_ld = {'@context': 'https://schema.org', '@type': 'Service', 'name': d['short'], 'serviceType': d['short'],
              'description': d['desc'].replace('&amp;', '&'), 'provider': {'@id': BASE + '#matrix'}, 'areaServed': 'Nederland'}
    ld = [ORG, svc_ld, crumbs(('Diensten', 'diensten.html'), (d['short'], d['slug'] + '.html'))]
    body = ''.join(f'<p>{b}</p>' for b in d['body'])
    points = ''.join(f'<li>{pt}</li>' for pt in d['points'])
    return f'''{head(d['seo'], d['desc'], 'assets/img/' + d['img'], ld=ld)}
<body class="page-svc">
{header(d['slug'] + '.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="{d['short']}">
  <div class="wrap">
    <nav class="crumb tag" aria-label="Kruimelpad"><a href="diensten.html">Diensten</a> / <b>{d['short']}</b></nav>
    {cue_head('Q1', d['short'], f'Dienst 0{i + 1} / 04')}
    <div class="intro-line">
      <h1 class="display reveal"><span class="visually-hidden">{d['title']}: </span>{d['h1']}</h1>
      <p class="lead reveal">{d['lead']}</p>
    </div>
    <div class="svc-hero unveil rm"><img src="assets/img/{d['img']}" alt="{d['title']}" loading="lazy"></div>
  </div>
</section>
<section class="section" style="padding-top:0" data-cue="Q2" data-cue-name="Wat we doen">
  <div class="wrap">
    {cue_head('Q2', 'Wat we doen')}
    <div class="svc-body">
      <div class="body-text reveal">{body}</div>
      <ul class="svc-points reveal">{points}</ul>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0" data-cue="Q3" data-cue-name="Projecten">
  <div class="wrap">
    {cue_head('Q3', 'Projecten', f'{len(projs)} shows')}
    <div class="minis">{dienst_cards(projs)}
    </div>
  </div>
</section>
<section class="section quote-block" style="padding-top:0">
  <div class="wrap reveal"><blockquote>{q}</blockquote><cite>{src}</cite></div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap others reveal"><span class="tag">Andere diensten</span>{others}</div>
</section>
{contact_block('Q4')}
</main>
{footer()}'''


# ---------------------------------------------------------------- Projectpagina's
def story_html(slug):
    st = STORIES.get(slug)
    if not st:
        return ''
    body = ''.join(f'<p>{b}</p>' for b in st['body'])
    facts = ''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v, l in st['facts'])
    return f'''<section class="section story" style="padding-top:0" data-cue="Q2.5" data-cue-name="Het verhaal">
  <div class="wrap">
    {cue_head('Q2.5', 'Het verhaal')}
    <div class="story-grid">
      <h2 class="title reveal">{st['title']}</h2>
      <div class="body-text reveal">{body}</div>
    </div>
    <div class="story-facts reveal">{facts}</div>
    <blockquote class="story-quote reveal">“{st['quote']}”</blockquote>
  </div>
</section>'''

def project_page(idx):
    slug, t, meta, role, client, single = PROJECTS[idx]
    cover, photos = project_photos(slug, single)
    prev_p, next_p = PROJECTS[idx - 1], PROJECTS[(idx + 1) % len(PROJECTS)]
    svcs = [d for d in DIENSTEN if any(m in role.lower() for m in d['match'])]
    svc_links = ''.join(f'<a href="{d["slug"]}.html">{d["short"]}</a>' for d in svcs)
    grid = ''.join(f'<button class="pp-ph reveal" type="button" data-i="{k}" aria-label="Foto {k + 1} groot bekijken"><img src="{ph}" alt="{t}, foto {k + 1}" loading="lazy"></button>' for k, ph in enumerate(photos))
    plain = t.replace('&amp;', '&')
    meta_plain = meta.replace('&amp;', '&')
    role_plain = role.replace('&amp;', '&')
    desc = f'{plain}{", " + meta_plain if meta else ""}: {role_plain}{". " + client if client else ""}. Een project van MATRIX E.I.L.'
    work_ld = {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': plain, 'description': desc,
               'image': BASE + cover, 'creator': {'@id': BASE + '#matrix'}}
    ld = [ORG, work_ld, crumbs(('Projecten', 'projecten.html'), (plain, f'project-{slug}.html'))]
    meta_html = f'<span>{meta}</span>' if meta else ''
    client_html = f'<div><span class="tag">Voor</span><b>{client}</b></div>' if client else ''
    if GTF in client:
        client_html = f'<div><span class="tag">Voor</span><b><a href="samenwerking-gtf.html">{client}</a></b></div>'
    log = next((r for r in SHOWLOG if r[4] == slug), None)
    url = log and press_for(log[0][:4], log[1])
    if url:
        client_html += f'<div><span class="tag">In de pers</span><a class="link-arrow" href="{url}" target="_blank" rel="noopener">Artikel op Highlite</a></div>'
    n = len(photos)
    count = f"{n} foto's" if n > 1 else '1 foto'
    return f'''{head(f"{plain} | Project | MATRIX E.I.L.", desc, cover, ld=ld)}
<body class="page-project">
{header(f'project-{slug}.html')}
<main>
<section class="pp-hero" data-cue="Q1" data-cue-name="{plain}">
  <img class="pp-bg" src="{cover}" alt="" fetchpriority="high">
  <div class="wrap">
    <nav class="crumb tag" aria-label="Kruimelpad"><a href="projecten.html">Projecten</a> / <b>{t}</b></nav>
    <h1 class="display">{t}</h1>
    <div class="pp-meta">{meta_html}<span>{count}</span></div>
  </div>
</section>
<section class="section" data-cue="Q2" data-cue-name="De opdracht">
  <div class="wrap pp-facts">
    <div><span class="tag">Rol van MATRIX</span><b>{role}</b></div>
    {client_html}
    <div><span class="tag">Disciplines</span><span class="pp-svcs">{svc_links or '—'}</span></div>
  </div>
</section>
{story_html(slug)}
<section class="section" style="padding-top:0" data-cue="Q3" data-cue-name="Foto's">
  <div class="wrap">
    {cue_head('Q3', "Foto's", f'{n} frames')}
    <div class="pp-grid{' single' if n == 1 else ''}" data-title="{t}" data-gallery='{json.dumps(photos)}'>{grid}</div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap pp-nav">
    <a href="project-{prev_p[0]}.html"><span class="tag">← Vorige show</span><b>{prev_p[1]}</b></a>
    <a href="projecten.html" class="all"><span class="tag">Overzicht</span><b>Alle projecten</b></a>
    <a href="project-{next_p[0]}.html" class="nx"><span class="tag">Volgende show →</span><b>{next_p[1]}</b></a>
  </div>
</section>
{contact_block('Q4')}
</main>
{footer()}'''


# ---------------------------------------------------------------- 404
def not_found():
    return f'''{head("Cue niet gevonden | MATRIX E.I.L.", "Deze pagina bestaat niet (meer).")}
<body class="page-404">
{header('404.html')}
<main>
<section class="section page-top lost" data-cue="Q404" data-cue-name="Cue niet gevonden">
  <div class="wrap">
    {cue_head('Q404', 'Cue niet gevonden', 'Error')}
    <h1 class="display reveal">Deze cue<br><em>bestaat niet.</em></h1>
    <p class="lead reveal" style="max-width:640px;margin-top:30px">“Wie het onverwachte niet verwacht, zal het niet vinden.” Heraclitus had gelijk, maar ergens tussen de tafel en deze pagina is de DMX-lijn doorgeknipt.</p>
    <div class="dmx reveal" aria-hidden="true"><svg viewBox="0 0 1000 150" preserveAspectRatio="none">
      <path class="cable" d="M0,110 C150,110 250,60 420,80 L470,86"/><path class="core" d="M0,110 C150,110 250,60 420,80 L470,86"/>
      <path class="cable" d="M520,70 C620,40 760,120 900,60"/><path class="core dead" d="M520,70 C620,40 760,120 900,60"/>
      <circle class="spark" cx="474" cy="84" r="4"/><circle class="spark" cx="482" cy="78" r="2" style="animation-delay:.3s"/>
      <rect class="fix" x="900" y="30" width="60" height="60" rx="6"/><circle class="lens" cx="930" cy="60" r="18"/>
    </svg>
    <div class="dmx-cap"><span>Universe <b>404</b></span><span>Signaal <b>verloren</b></span><span>Fixture <b>geen data</b></span></div></div>
    <div class="btns reveal" style="margin-top:40px"><a class="btn fill" href="index.html">Terug naar Q1</a><a class="btn" href="projecten.html">Projecten</a><a class="btn" href="diensten.html">Diensten</a></div>
  </div>
</section>
</main>
{footer()}'''


# ---------------------------------------------------------------- Operators
CONSOLES = [
    ('grandMA3', 'Lichttafel', 'Voor grote shows en complexe rigs: van programmeren tot live busking.'),
    ('Infinity Chimp', 'Lichttafel', 'Snel en flexibel, ook voor kleinere podia en tours. Met eigen macro’s uit ARGUS TREEHOUSE in ontwikkeling.'),
    ('Resolume', 'Video', 'Visuals en content live op het ritme van de show, op LED-wanden en schermen.'),
    ('Capture', 'Visualisatie', 'Shows vooraf in 3D opbouwen en programmeren, zodat je op locatie tijd wint.'),
]
RIDER = [
    ('Plek aan FOH', 'Met vrij zicht op het podium en op de schermen.'),
    ('Stroom', 'Een eigen, schone groep voor tafel en laptop.'),
    ('Data', 'Netwerk of DMX tot aan FOH, liefst met een reservelijn.'),
    ('Info vooraf', 'Timetable, rigplot, patch en het contact van de productie, een paar dagen voor de show.'),
    ('Tijd om te focussen', 'Een donker moment in de opbouw om posities en focus te zetten.'),
    ('Crewcatering', 'Eten en drinken. Een operator op een lege maag mist cues.'),
]


def operators():
    con = ''.join(f'<article class="con reveal"><span class="tag">{k}</span><h3>{n}</h3><p>{d}</p></article>' for n, k, d in CONSOLES)
    rider = ''.join(f'<li class="reveal"><span class="sn">{i + 1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(RIDER))
    ld = [ORG, crumbs(('Operators', 'operators.html'))]
    return f'''{head("Licht- en video-operator inhuren | MATRIX E.I.L.", "Een ervaren lichtoperator, programmeur of VJ nodig op grandMA3, Infinity Chimp of Resolume? Of ben je zelf operator en wil je met MATRIX werken? Lees hier hoe.", ld=ld)}
<body class="page-svc page-ops">
{header('operators.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Operators">
  <div class="wrap">
    {cue_head('Q1', 'Operators', 'Achter de tafel')}
    <div class="intro-line">
      <h1 class="display reveal">Achter<br><em>de tafel.</em></h1>
      <p class="lead reveal">Een show is zo goed als de persoon die hem draait. Of je nu een operator zoekt voor je podium, of zelf achter de tafel staat en met ons wilt werken: hier lees je hoe dat gaat.</p>
    </div>
    <div class="ops-split">
      <a class="ops-card reveal" href="#inhuren"><span class="tag">Voor producties</span><h2>Operator inhuren</h2><p>Licht programmeren en draaien, of visuals live op je schermen.</p><span class="link-arrow">Lees meer</span></a>
      <a class="ops-card reveal" href="#aanmelden"><span class="tag">Voor operators</span><h2>Werken met MATRIX</h2><p>Freelance operator, programmeur of VJ? Meld je.</p><span class="link-arrow">Lees meer</span></a>
    </div>
  </div>
</section>

<section class="section" id="inhuren" style="padding-top:0" data-cue="Q2" data-cue-name="Inhuren">
  <div class="wrap">
    {cue_head('Q2', 'Operator inhuren', 'Licht · Video')}
    <div class="svc-body">
      <div class="body-text reveal">
        <p>MATRIX levert lichtprogrammeurs, lichtoperators en VJ’s voor festivals, evenementen en tours. We stappen in op jouw rig en jouw ontwerp, of nemen het ontwerp zelf mee.</p>
        <p>We komen voorbereid: de showfile staat vooraf klaar waar dat kan, de timetable is doorgenomen en we weten wie je productiecontact is. Op de dag zelf draaien we de show op het moment, met oog voor de artiest en het publiek.</p>
        <p>Van een enkele avond op een stage tot meerdere dagen festival: <a href="lichtprogrammeur.html">lees meer over lichtprogrammering</a> of <a href="vj-visuals.html">over VJ en visuals</a>.</p>
      </div>
      <div class="cons">{con}</div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" data-cue="Q3" data-cue-name="Rider">
  <div class="wrap">
    {cue_head('Q3', 'Operator rider', 'Wat we nodig hebben')}
    <h2 class="title reveal">De rider<br><em>van de tafel.</em></h2>
    <ol class="rider-list">{rider}
    </ol>
  </div>
</section>

<section class="section" id="aanmelden" style="padding-top:0" data-cue="Q4" data-cue-name="Aanmelden">
  <div class="wrap">
    {cue_head('Q4', 'Werken met MATRIX', 'Freelancers')}
    <div class="intro-line">
      <h2 class="title reveal">Sta jij<br><em>achter de tafel?</em></h2>
      <div class="reveal">
        <p class="lead">We werken graag met operators, programmeurs en VJ’s die hun vak verstaan en rustig blijven als het spannend wordt.</p>
        <p style="margin-top:18px;color:var(--muted)">Stuur een mail met wie je bent, op welke tafels en software je werkt, een paar shows die je draaide en waar je woont. Een showreel of Instagram helpt.</p>
        <div class="btns" style="margin-top:26px"><a class="btn fill" href="mailto:{MAIL}?subject=Operator%20bij%20MATRIX">Meld je aan</a><a class="btn" href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a><a class="btn" href="soundcheck.html">{L3('Eerst de soundcheck', 'Take the soundcheck first', 'Erst der Soundcheck')} →</a></div>
      </div>
    </div>
  </div>
</section>
{contact_block('Q5')}
</main>
{footer()}'''


# ---------------------------------------------------------------- Voor wie
DOELGROEPEN = [
    dict(slug='voor-festivals', short='Festivals', h1='Licht voor<br><em>festivals.</em>',
         seo='Lichtontwerp en lichtoperator voor festivals | MATRIX E.I.L.',
         desc='Lichtontwerp, programmering, operators en LED voor festivals en stages. MATRIX werkte op o.a. Paaspop, Pinkpop, Essential, Decibel Outdoor en Electrisize.',
         lead='Meerdere stages, wisselende acts en een strakke timetable. Wij zorgen dat elk podium een eigen gezicht heeft en dat de show op elke stage staat.',
         body=['Op een festival komt alles samen: veel artiesten achter elkaar, korte changeovers en weinig tijd om te programmeren. Daarom bereiden we de show vooraf voor waar het kan, en weten we op de dag precies wat er per act nodig is.',
               'We leveren het lichtontwerp voor een stage, programmeren en draaien de shows, of stappen in als operator op een bestaande rig. Ook visuals en LED nemen we mee, zodat licht en beeld één geheel vormen.'],
         points=['Lichtontwerp per stage', 'Programmering vooraf, in 3D waar het kan', 'Operators voor elke act', 'Visuals en LED in dezelfde lijn'],
         keys=['Festival', 'Paaspop', 'Pinkpop', 'Decibel', 'Electrisize', 'Soenda', 'Lake Dance', 'Groove Garden', 'Harmony', 'ParkCity', 'Woeësj', 'Power Weekend']),
    dict(slug='voor-carnaval', short='Carnaval', h1='Licht voor<br><em>carnaval.</em>',
         seo='Licht en visuals voor carnaval | MATRIX E.I.L.',
         desc='Licht, visuals en programmering voor carnavalsfeesten, pleinfeesten, carnavalsfinales en carnavalsradio in Limburg. Van Groëte Gulpener Vastelaoves Finale tot Carnaval Radio.',
         lead='Carnaval is in Limburg geen feestje, het is een seizoen. Van finale op het marktplein tot pleinfeest en live radio: wij zorgen dat het er groot uitziet.',
         body=['Carnaval vraagt om licht dat feest uitstraalt en toch strak loopt. Optredens, uitreikingen en live uitzendingen wisselen elkaar snel af, en alles moet in één keer goed.',
               'We werkten op onder meer de Groëte Gulpener Vastelaoves Finale, Carnaval Radio, Koning Carnaval en Halfvasten. We weten hoe zo’n avond loopt en wat er op het juiste moment moet gebeuren.'],
         points=['Licht voor zalen, tenten en pleinen', 'Programmering voor live tv en radio', 'Visuals op schermen', 'Ervaring met het Limburgse carnavalsseizoen'],
         keys=['Carnaval', 'Gulpener', 'Halfvasten', 'Pleinfeest', 'Gulden Humor']),
    dict(slug='voor-verenigingen', short='Scholen en verenigingen', h1='Licht voor<br><em>verenigingen.</em>',
         seo='Licht en stage voor jubilea, scholen en verenigingen | MATRIX E.I.L.',
         desc='Stage- en lichtontwerp voor jubilea, talentenshows, schuttersfeesten en verenigingsfeesten. Zoals 100 jaar Sportclub’25, 90 jaar G.V. Wilhelmina en ZLF 2025.',
         lead='Een jubileum, een talentenshow of een schuttersfeest verdient net zo goed een show om nooit te vergeten. Wij maken het groot, binnen jullie mogelijkheden.',
         body=['Bij verenigingen en scholen draait het om de mensen op het podium: leden, leerlingen, vrijwilligers. Wij zorgen dat zij er op hun mooist uitzien, met licht dat het verhaal van de avond vertelt.',
               'We denken mee vanaf het eerste idee, ontwerpen het podium en het licht, en draaien de show zelf. Zo hoeft de organisatie zich alleen nog druk te maken over het feest.'],
         points=['Stage- en lichtontwerp op maat', 'Meedenken vanaf het eerste idee', 'Show op muziek of timecode', 'Eén aanspreekpunt van begin tot eind'],
         keys=['Sportclub', 'Wilhelmina', 'Talentenshow', 'ZLF', 'USC', 'Gulden Humor']),
]


def doelgroep_page(d):
    rows = [r for r in SHOWLOG if any(k.lower() in r[1].lower() for k in d['keys'])]
    pages = {slug for slug, *_ in PROJECTS} | set(STORIES)
    lis = ''.join(f'<li><span class="sl-show">{f"<a href=\'project-{r[4]}.html\'>{r[1]}</a>" if r[4] in pages else r[1]}</span><span class="sl-role">{r[2]}</span><span class="sl-client">{r[0]}</span></li>' for r in reversed(rows))
    others = ''.join(f'<a href="{o["slug"]}.html">{o["short"]} →</a>' for o in DOELGROEPEN if o is not d)
    svc_ld = {'@context': 'https://schema.org', '@type': 'Service', 'name': f"Licht en visuals voor {d['short'].lower()}", 'description': d['desc'],
              'provider': {'@id': BASE + '#matrix'}, 'areaServed': 'Nederland'}
    ld = [ORG, svc_ld, crumbs((d['short'], d['slug'] + '.html'))]
    body = ''.join(f'<p>{b}</p>' for b in d['body'])
    points = ''.join(f'<li>{p}</li>' for p in d['points'])
    return f'''{head(d['seo'], d['desc'], ld=ld)}
<body class="page-svc">
{header(d['slug'] + '.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="{d['short']}">
  <div class="wrap">
    {cue_head('Q1', 'Voor ' + d['short'].lower())}
    <div class="intro-line">
      <h1 class="display reveal">{d['h1']}</h1>
      <p class="lead reveal">{d['lead']}</p>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0" data-cue="Q2" data-cue-name="Aanpak">
  <div class="wrap">
    {cue_head('Q2', 'Aanpak')}
    <div class="svc-body">
      <div class="body-text reveal">{body}</div>
      <ul class="svc-points reveal">{points}</ul>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0" data-cue="Q3" data-cue-name="Gedraaid">
  <div class="wrap">
    {cue_head('Q3', 'Uit het logboek', f'{len(rows)} producties')}
    <div class="sl-year reveal"><h3><b>Gedraaid</b><span>selectie uit het <a href="projecten.html#showlog">showlog</a></span></h3><ul>{lis}</ul></div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap others reveal"><span class="tag">Ook voor</span>{others}<a href="operators.html">Operators →</a></div>
</section>
{contact_block('Q4')}
</main>
{footer()}'''


# ---------------------------------------------------------------- FAQ
FAQ = [
    ('Wat doet MATRIX E.I.L. precies?', 'We verzorgen het visuele plaatje van live producties: stage- en lichtontwerp, lichtprogrammering, live operation, VJ en visuals, en LED-techniek. Dat kan los, of alles in één hand.'),
    ('Wat kost een lichtontwerp of een operator?', 'Dat hangt af van de grootte van het podium, het aantal showdagen en hoeveel voorbereiding er nodig is. Stuur ons je datum, locatie en wat je in gedachten hebt, dan krijg je snel een voorstel op maat.'),
    ('Hoe ver van tevoren moet ik boeken?', 'Hoe eerder, hoe beter, zeker in het festival- en carnavalsseizoen. Voor een ontwerp hebben we graag een paar weken tot maanden voorbereiding. Voor een operator op een bestaande rig kan het soms ook op korte termijn, vraag het gerust.'),
    ('Leveren jullie ook het materiaal?', 'Dat verschilt per productie. Vaak werken we samen met verhuur- en techniekbedrijven die het materiaal leveren, terwijl wij het ontwerp, de programmering en de show verzorgen. We denken graag mee over de beste oplossing.'),
    ('Op welke lichttafels werken jullie?', 'Vooral op grandMA3 en Infinity Chimp. Voor video werken we met Resolume, en shows bouwen we vooraf op in Capture. <a href="operators.html">Lees meer over onze operators</a>.'),
    ('Werken jullie alleen in Limburg?', 'We werken veel in Limburg, maar draaien net zo goed shows in de rest van het land, van Paaspop en Pinkpop tot Decibel Outdoor.'),
    ('Kunnen jullie ook alleen programmeren, zonder ontwerp?', 'Zeker. We stappen in op een bestaand ontwerp of rig, programmeren de show en draaien hem live. Of we programmeren vooraf en geven de showfile door aan jullie eigen operator.'),
    ('Wat is ARGUS Systems?', 'ARGUS Systems is de softwaretak van MATRIX. We bouwen tools voor productie en showoperators, ontstaan uit problemen die we op de vloer zelf tegenkwamen. <a href="argus.html">Bekijk ARGUS</a>.'),
    ('Hoe neem ik contact op?', f'Het snelst via <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a> of mail naar <a href="mailto:{MAIL}">{MAIL}</a>. Je kunt ons ook vinden op <a href="{INSTA}" target="_blank" rel="noopener">Instagram</a>.'),
]


def faq():
    import re as _re
    items = ''.join(f'<details class="qa reveal"><summary><span class="qn">Q{i + 1:02d}</span>{q}</summary><div><p>{a}</p></div></details>' for i, (q, a) in enumerate(FAQ))
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': _re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}
    return f'''{head("Veelgestelde vragen | MATRIX E.I.L.", "Antwoorden op veelgestelde vragen over lichtontwerp, lichtoperators, VJ en LED: wat het kost, hoe ver vooruit je boekt en op welke tafels we werken.", ld=[ORG, faq_ld, crumbs(('FAQ', 'faq.html'))])}
<body class="page-svc">
{header('faq.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="FAQ">
  <div class="wrap">
    {cue_head('Q1', 'Veelgestelde vragen', f'{len(FAQ)} vragen')}
    <div class="intro-line">
      <h1 class="display reveal">Vragen<br><em>uit de zaal.</em></h1>
      <p class="lead reveal">De vragen die we het vaakst krijgen, met een eerlijk antwoord. Staat jouw vraag er niet bij? Stuur hem gerust.</p>
    </div>
    <div class="faq">{items}</div>
  </div>
</section>
{contact_block('Q2')}
</main>
{footer()}'''


# ---------------------------------------------------------------- Woordenlijst
TERMEN = [
    ('Art-Net', 'Een protocol om DMX-data over een gewoon netwerk te sturen. Zo gaan veel universes over één kabel.'),
    ('Beam', 'Een lamp met een smalle, strakke lichtbundel. Goed zichtbaar in rook, voor scherpe lijnen in de lucht.'),
    ('Blinder', 'Een felle lamp die op het publiek is gericht, voor korte momenten van verblinding bij een drop of climax.'),
    ('Busking', 'Live licht draaien zonder vaste cues, op gevoel en op de muziek. Veel gebruikt bij dance-acts.'),
    ('Capture', 'Software om een lichtshow vooraf in 3D te bouwen en te programmeren, zodat je op locatie tijd wint.'),
    ('Changeover', 'De ombouw tussen twee acts op hetzelfde podium.'),
    ('Cue', 'Een opgeslagen moment in de show: welke lampen aan staan, in welke kleur, positie en intensiteit.'),
    ('Cuelijst', 'Een reeks cues achter elkaar, die je met GO één voor één afspeelt.'),
    ('DMX', 'Het standaard stuursignaal voor licht. Eén DMX-universe stuurt tot 512 kanalen aan.'),
    ('FOH', 'Front of house: de plek in de zaal waar licht, geluid en video worden bediend.'),
    ('Fixture', 'Een lamp of apparaat dat je vanaf de lichttafel aanstuurt.'),
    ('grandMA3', 'Een veelgebruikte lichttafel voor grote shows en festivals.'),
    ('Haze', 'Fijne nevel die de lichtbundels zichtbaar maakt in de lucht.'),
    ('Infinity Chimp', 'Een lichttafel van Highlite, snel en flexibel voor podia en tours.'),
    ('LD', 'Lighting designer: de lichtontwerper die bepaalt hoe de show eruitziet.'),
    ('LED-wand', 'Een groot scherm opgebouwd uit LED-panelen, voor visuals en live beeld.'),
    ('Moving head', 'Een lamp met een draaiende kop die je op afstand kunt richten, kleuren en laten bewegen.'),
    ('MVR', 'My Virtual Rig: een bestandsformaat om een complete rig met posities en patch uit te wisselen tussen programma’s.'),
    ('Operator', 'De persoon die tijdens de show de lichttafel of video bedient.'),
    ('Patch', 'De koppeling tussen de lampen en hun DMX-adressen, zodat de tafel weet welke lamp waar zit.'),
    ('Pixel pitch', 'De afstand tussen de pixels van een LED-scherm. Hoe kleiner, hoe scherper het beeld van dichtbij.'),
    ('Pixelmapping', 'Video of effecten over losse lampen of LED-strips verdelen alsof het pixels van een scherm zijn.'),
    ('Programmeur', 'Degene die de show in de lichttafel bouwt: cues, effecten en paletten.'),
    ('Resolume', 'Software voor live visuals en VJ, veel gebruikt op festivals en in clubs.'),
    ('sACN', 'Een netwerkprotocol voor DMX-data, net als Art-Net.'),
    ('Speedmaster', 'Een regelaar op de lichttafel die de snelheid van effecten op het tempo van de muziek zet.'),
    ('Strobe', 'Een lamp die zeer kort en fel flitst.'),
    ('Timecode', 'Een tijdsignaal waarmee licht, video en muziek precies synchroon lopen.'),
    ('Truss', 'De aluminium constructie waaraan lampen, schermen en speakers hangen.'),
    ('VJ', 'Video jockey: maakt en mixt live visuals op het ritme van de muziek.'),
    ('Volgspot', 'Een lamp die een artiest over het podium volgt, met de hand of automatisch.'),
    ('Wash', 'Een lamp met een brede, zachte lichtbundel om vlakken en mensen in te kleuren.'),
]


def woordenlijst():
    letters = sorted({t[0][0].upper() for t in TERMEN})
    idx = ''.join(f'<a href="#l-{l}">{l}</a>' for l in letters)
    groups = ''
    for l in letters:
        items = ''.join(f'<div class="term" id="t-{t.lower().replace(" ", "-")}"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in TERMEN if t[0].upper() == l)
        groups += f'<section class="tg reveal" id="l-{l}"><h2>{l}</h2><dl>{items}</dl></section>'
    term_ld = {'@context': 'https://schema.org', '@type': 'DefinedTermSet', 'name': 'Woordenlijst licht en video', 'hasDefinedTerm': [
        {'@type': 'DefinedTerm', 'name': t, 'description': d} for t, d in TERMEN]}
    return f'''{head("Woordenlijst licht en video: van DMX tot volgspot | MATRIX E.I.L.", "Wat is een cue, DMX, haze of pixel pitch? De woordenlijst van MATRIX E.I.L. legt de belangrijkste termen uit licht, video en LED kort en helder uit.", ld=[ORG, term_ld, crumbs(('Woordenlijst', 'woordenlijst.html'))])}
<body class="page-svc">
{header('woordenlijst.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Woordenlijst">
  <div class="wrap">
    {cue_head('Q1', 'Woordenlijst', f'{len(TERMEN)} termen')}
    <div class="intro-line">
      <h1 class="display reveal">Vaktaal,<br><em>vertaald.</em></h1>
      <p class="lead reveal">Op de vloer praten we in afkortingen. Hier staat wat ze betekenen, van Art-Net tot wash.</p>
    </div>
    <nav class="az reveal" aria-label="Letters">{idx}</nav>
    <div class="terms">{groups}</div>
  </div>
</section>
{contact_block('Q2')}
</main>
{footer()}'''



# ---------------------------------------------------------------- Verhaalpagina's zonder fotoreeks
def story_page(slug):
    st = STORIES[slug]
    log = next(r for r in SHOWLOG if r[4] == slug)
    year, show, role, client = log[0], log[1], log[2], log[3]
    url = press_for(year[:4], show)
    press = f'<div><span class="tag">In de pers</span><a class="link-arrow" href="{url}" target="_blank" rel="noopener">Artikel op Highlite</a></div>' if url else ''
    desc = f"{st['name']}, {st['meta']} ({year}): {role}. Een project van MATRIX E.I.L. voor {client}."
    ld = [ORG, {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': st['name'], 'description': desc, 'creator': {'@id': BASE + '#matrix'}},
          crumbs(('Projecten', 'projecten.html'), (st['name'], f'project-{slug}.html'))]
    return f'''{head(f"{st['name']} | Project | MATRIX E.I.L.", desc, ld=ld)}
<body class="page-project">
{header(f'project-{slug}.html')}
<main>
<section class="pp-hero pp-hero-text" data-cue="Q1" data-cue-name="{st['name']}">
  <div class="wrap">
    <nav class="crumb tag" aria-label="Kruimelpad"><a href="projecten.html">Projecten</a> / <b>{st['name']}</b></nav>
    <h1 class="display">{st['name']}</h1>
    <div class="pp-meta"><span>{st['meta']}, {year}</span></div>
  </div>
</section>
<section class="section" data-cue="Q2" data-cue-name="De opdracht">
  <div class="wrap pp-facts">
    <div><span class="tag">Rol van MATRIX</span><b>{role}</b></div>
    <div><span class="tag">Voor</span><b>{client}</b></div>
    {press}
  </div>
</section>
{story_html(slug)}
<section class="section" style="padding-top:0">
  <div class="wrap others reveal"><span class="tag">Meer</span><a href="projecten.html#showlog">Terug naar het showlog →</a>{'<a href="samenwerking-gtf.html">Meer met GTF →</a>' if client == GTF else ''}<a href="voor-verenigingen.html">Voor verenigingen →</a></div>
</section>
{contact_block('Q4')}
</main>
{footer()}'''


# ---------------------------------------------------------------- Samenwerking GTF


def gtf():
    rows = [r for r in SHOWLOG if r[3] == GTF]
    pages = {slug for slug, *_ in PROJECTS} | set(STORIES)
    cards = ''
    for span, show, role, client, slug in reversed(rows):
        if slug not in STORIES:
            continue
        st = STORIES[slug]
        proj = next((p for p in PROJECTS if p[0] == slug), None)
        name = proj[1] if proj else st['name']
        if proj:
            cover, _ = project_photos(slug, proj[5])
            media = f'<span class="mini-img rm"><img src="{cover}" alt="{name}" loading="lazy"></span>'
        else:
            media = f'<span class="gtf-card-t" aria-hidden="true"><span>{span}</span><b>{st["facts"][0][0]}</b><small>{st["facts"][0][1]}</small></span>'
        cards += f'''
      <a class="mini gtf-card reveal" href="project-{slug}.html">{media}<span class="mini-t"><b>{name}</b><small>{span} · {st['title'].replace('<em>', '').replace('</em>', '')}</small></span></a>'''
    lis = ''.join(f'<li><span class="sl-show">{f"<a href=\'project-{r[4]}.html\'>{r[1]} <span aria-hidden=\'true\'>→</span></a>" if r[4] in pages else r[1]}</span><span class="sl-role">{r[2]}</span><span class="sl-client">{r[0]}</span></li>' for r in reversed(rows))
    years = sorted({r[0][:4] for r in rows})
    desc = f'MATRIX E.I.L. en {GTF}: {len(rows)} producties sinds {years[0]}, van Woeësj-Stock en Sportclub’25 tot ZLF en carnaval. GTF levert de techniek, MATRIX het ontwerp, de programmering en de bediening.'
    ld = [ORG, crumbs(('MATRIX × GTF', 'samenwerking-gtf.html'))]
    return f'''{head(f"MATRIX × GTF Franzen Sound Light Vision | MATRIX E.I.L.", desc, 'assets/img/proj/woeesj-stock/01.jpg', ld=ld)}
<body class="page-svc page-gtf">
{header('samenwerking-gtf.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="MATRIX × GTF">
  <div class="wrap">
    {cue_head('Q1', 'MATRIX × GTF', f'Sinds {years[0]}')}
    <div class="intro-line">
      <h1 class="display reveal">Matrix<br><em>× GTF.</em></h1>
      <div class="reveal">
        <p class="lead">Een groot deel van onze eigen ontwerpen maakten we met {GTF}. GTF levert de techniek, MATRIX het stage- en lichtontwerp, de programmering en de bediening. Samen zetten we één beeld neer, van gymzaal tot festivaltent.</p>
        <div class="log-stats"><div><b>{len(rows)}</b><span>Producties samen</span></div><div><b>’{years[0][2:]}–’{years[-1][2:]}</b><span>Seizoenen</span></div><div><b>{sum(1 for r in rows if r[4] in STORIES)}</b><span>Verhalen</span></div></div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" data-cue="Q2" data-cue-name="Rolverdeling">
  <div class="wrap">
    {cue_head('Q2', 'Rolverdeling', 'Twee partijen · één beeld')}
    <div class="gtf-split">
      <div class="gtf-side reveal"><span class="tag">GTF Franzen</span><h2>De techniek</h2><p>Materiaal, opbouw en de technische basis van de productie.</p></div>
      <div class="gtf-x reveal" aria-hidden="true">×</div>
      <div class="gtf-side reveal"><span class="tag">MATRIX</span><h2>Het beeld</h2><p>Stage- en lichtontwerp, programmering en live bediening, en waar nodig video en special FX.</p></div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" data-cue="Q3" data-cue-name="Verhalen">
  <div class="wrap">
    {cue_head('Q3', 'Verhalen', 'Uit het veld')}
    <h2 class="title reveal">Wat we<br><em>samen bouwden.</em></h2>
    <div class="gtf-cards">{cards}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" data-cue="Q4" data-cue-name="Logboek">
  <div class="wrap">
    {cue_head('Q4', 'Uit het logboek', f'{len(rows)} producties')}
    <div class="sl-year reveal"><h3><b>Met GTF</b><span>uit het <a href="projecten.html#showlog">volledige showlog</a></span></h3><ul>{lis}</ul></div>
  </div>
</section>
{contact_block('Q5')}
</main>
{footer()}'''


# ---------------------------------------------------------------- Aanvraag
WIZ = [
    ('type', 'Wat voor evenement?', 'Kies wat het beste past.', False,
     ['Festival', 'Carnaval', 'Jubileum of vereniging', 'Club- of dance-event', 'Bedrijfsevent', 'Iets anders']),
    ('need', 'Wat heb je nodig?', 'Meerdere keuzes kan.', True,
     ['Het complete plaatje', 'Stage- en lichtontwerp', 'Lichtprogrammeur of operator', 'VJ en visuals', 'LED-schermen', 'Weet ik nog niet']),
    ('size', 'Hoe groot wordt het?', 'Een schatting is genoeg.', False,
     ['Tot 500 bezoekers', '500 tot 2.000', '2.000 tot 10.000', 'Meer dan 10.000']),
]


def aanvraag():
    steps = ''
    for i, (key, q, hint, multi, opts) in enumerate(WIZ):
        chips = ''.join(f'<button type="button" class="wz-opt" data-v="{o}" aria-pressed="false">{o}</button>' for o in opts)
        steps += f'''
      <fieldset class="wz-step{' on' if i == 0 else ''}" data-key="{key}" data-multi="{'1' if multi else '0'}">
        <legend><span class="q">Q{i + 1}</span>{q}</legend>
        <p class="wz-hint">{hint}</p>
        <div class="wz-opts">{chips}</div>
      </fieldset>'''
    ld = [ORG, crumbs(('Aanvraag', 'aanvraag.html'))]
    return f'''{head("Aanvraag: stel je show samen | MATRIX E.I.L.", "Vraag in een minuut licht, visuals of LED aan voor je festival of evenement. Klik aan wat je nodig hebt en stuur het direct via WhatsApp of mail.", ld=ld)}
<body class="page-svc page-wiz">
{header('aanvraag.html')}
<main>
<section class="section page-top" data-cue="Q1" data-cue-name="Aanvraag">
  <div class="wrap">
    {cue_head('Q1', 'Aanvraag', 'Standby')}
    <div class="intro-line">
      <h1 class="display reveal">Stel je<br><em>show samen.</em></h1>
      <p class="lead reveal">Vier korte stappen. Aan het eind staat je aanvraag klaar als WhatsApp-bericht of mail, en wij reageren met een eerste idee.</p>
    </div>
    <form class="wz reveal" novalidate>
      <div class="wz-bar" aria-hidden="true"><span></span></div>
      <div class="wz-cues" aria-hidden="true"><span class="on">Q1</span><span>Q2</span><span>Q3</span><span>Q4</span><span>GO</span></div>{steps}
      <fieldset class="wz-step" data-key="info">
        <legend><span class="q">Q4</span>De details</legend>
        <p class="wz-hint">Alles is optioneel, maar hoe meer we weten, hoe beter ons eerste idee.</p>
        <div class="wz-fields">
          <label><span>Naam evenement</span><input name="event" autocomplete="off"></label>
          <label><span>Datum</span><input name="date" placeholder="bijv. 14 juni 2027"></label>
          <label><span>Plaats</span><input name="place"></label>
          <label><span>Jouw naam</span><input name="name" autocomplete="name"></label>
          <label class="wide"><span>Organisatie</span><input name="org" autocomplete="organization"></label>
          <label class="wide"><span>Nog iets dat we moeten weten?</span><textarea name="note" rows="3"></textarea></label>
        </div>
      </fieldset>
      <fieldset class="wz-step wz-go" data-key="go">
        <legend><span class="q">GO</span>Klaar om te versturen</legend>
        <pre class="wz-sum"></pre>
        <div class="btns"><a class="btn fill wz-wa" href="{WHATSAPP}" target="_blank" rel="noopener">Verstuur via WhatsApp</a><a class="btn wz-mail" href="mailto:{MAIL}">Verstuur via mail</a></div>
      </fieldset>
      <div class="wz-nav"><button type="button" class="wz-back" hidden>← Terug</button><button type="button" class="btn wz-next">Volgende</button></div>
    </form>
  </div>
</section>
</main>
{footer(f'<script src="assets/js/aanvraag.js?v={ver("assets/js/aanvraag.js")}"></script>')}'''


PAGES = {'index.html': home, 'diensten.html': diensten, 'projecten.html': projecten, 'over.html': over,
         'argus.html': argus, 'privacy.html': privacy, '404.html': not_found,
         'operators.html': operators, 'faq.html': faq, 'woordenlijst.html': woordenlijst,
         'samenwerking-gtf.html': gtf, 'aanvraag.html': aanvraag, METRON_BETA: metron_beta, FILMS_PAGE: aftermovies, ROADMAP_PAGE: argus_roadmap, AGENDA_PAGE: agenda, METRON_DL: metron_download, VOLKOV_PAGE: volkov_page, DESK_PAGE: desk_page, QUIZ_PAGE: quiz_page, WHY_PAGE: why_page, SC_PAGE: soundcheck_page, CT_PAGE: calltime_page, AM_PAGE: achter_page}
for _s in STORIES:
    if _s not in {p[0] for p in PROJECTS}:
        PAGES[f'project-{_s}.html'] = (lambda k: lambda: story_page(k))(_s)
for _g in DOELGROEPEN:
    PAGES[_g['slug'] + '.html'] = (lambda g: lambda: doelgroep_page(g))(_g)
for _k, _t in enumerate(ARGUS_TOOLS):
    PAGES[TOOL_PAGE[_t[0]][0]] = (lambda k: lambda: tool_page(k))(_k)
PAGES[AXIS_PAGE] = axis_page
for _d in DIENSTEN:
    PAGES[_d['slug'] + '.html'] = (lambda d: lambda: dienst_page(d))(_d)
for _i, _p in enumerate(PROJECTS):
    PAGES[f'project-{_p[0]}.html'] = (lambda i: lambda: project_page(i))(_i)


def _contact_anchor(fn):
    """De Contact-knop in het menu wijst naar #contact. Pagina's zonder contactblok krijgen
    een anker vlak boven de footer (met de contactgegevens), net als privacy en de tool-pagina's."""
    def page():
        html = fn()
        if 'id="contact"' not in html:
            html = html.replace('</main>', '<div id="contact"></div>\n</main>', 1)
        return html
    return page


PAGES = {_n: _contact_anchor(_f) for _n, _f in PAGES.items()}

import re

_TR = sorted(((nl.replace('{N}', str(len(SHOWLOG))), en.replace('{N}', str(len(SHOWLOG))), de.replace('{N}', str(len(SHOWLOG))))
              for nl, en, de in TR), key=lambda t: -len(t[0]))
_TR_EN = sorted(((nl.replace('{N}', str(len(SHOWLOG))), en.replace('{N}', str(len(SHOWLOG)))) for nl, en in TR_EN),
                key=lambda t: -len(t[0]))


def seg_de(text):
    """Duitse versie van een stuk tekst (na TR), of None als het zo kan blijven."""
    if text in SEG_DE:
        return SEG_DE[text]
    new = text
    for pat, rep in RE_DE:
        new = re.sub(pat, rep, new)
    return new if new != text else None


def seg_en(text):
    """Engelse versie van een stuk tekst, of None als het zo kan blijven."""
    if text in SEG_EN:
        return SEG_EN[text]
    new = text
    for pat, rep in RE_EN:
        new = re.sub(pat, rep, new)
    return new if new != text else None


def localize(html, lang):
    """Vertaalt een Nederlandse pagina en zet de links om naar de taalmap."""
    i = LANGS.index(lang)
    for t in _TR:
        html = html.replace(t[0], t[i])
    if lang == 'en':
        for nl, en in _TR_EN:
            html = html.replace(nl, en)
        html = walk(html, seg_en)
    if lang == 'de':
        html = walk(html, seg_de)

    def fix(m):
        attr, val = m.group(1), m.group(2)
        if re.match(r'(https?:|mailto:|tel:|#|\.\./|data:|//)', val) or not val:
            return m.group(0)
        path, _, frag = val.partition('#')
        if path in PAGES and has_lang(lang, path):
            path = lang_name(lang, path)
        else:
            path = '../' + path
        return f'{attr}="{path}{"#" + frag if frag else ""}"'
    html = re.sub(r'"item": "' + re.escape(BASE) + r'([^"#]*)"',
                  lambda m: f'"item": "{BASE}{lang_path(lang, m.group(1) or "index.html").replace("index.html", "")}"'
                  if (m.group(1) or 'index.html') in PAGES else m.group(0), html)
    html = re.sub(r'\bsrcset="([^"]*)"', lambda m: 'srcset="' + ', '.join(
        c if re.match(r'(https?:|/|\.\./|data:)', c) else '../' + c for c in m.group(1).split(', ')) + '"', html)
    return re.sub(r'\b(href|src|data-cover|data-href|poster)="([^"]*)"', fix, html)


def image_size(path):
    """Breedte en hoogte van een PNG, JPEG of WebP uit de header (zonder extra bibliotheken)."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return int.from_bytes(data[16:20], 'big'), int.from_bytes(data[20:24], 'big')
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        kind = data[12:16]
        if kind == b'VP8X':
            return 1 + int.from_bytes(data[24:27], 'little'), 1 + int.from_bytes(data[27:30], 'little')
        if kind == b'VP8 ':
            return int.from_bytes(data[26:28], 'little') & 0x3FFF, int.from_bytes(data[28:30], 'little') & 0x3FFF
        if kind == b'VP8L':
            b = int.from_bytes(data[21:25], 'little')
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        return None
    if data[:2] == b'\xff\xd8':
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                return int.from_bytes(data[i + 7:i + 9], 'big'), int.from_bytes(data[i + 5:i + 7], 'big')
            i += 2 + int.from_bytes(data[i + 2:i + 4], 'big')
    return None


def img_dims(html, out_path):
    """Zet width/height (echte afmetingen van het bestand) op elke <img> die ze nog mist,
    zodat de browser ruimte reserveert en de pagina niet verspringt tijdens het laden.
    De CSS zet height:auto op img, dus de weergave verandert niet."""
    def fix(m):
        tag = m.group(0)
        if re.search(r'\swidth=', tag) or re.search(r'\sheight=', tag):
            return tag
        src = re.search(r'\ssrc="([^"]+)"', tag)
        if not src or re.match(r'^(?:[a-z]+:|//|\{)', src.group(1)):
            return tag
        url = src.group(1).split('?')[0].split('#')[0]
        f = ROOT / url.lstrip('/') if url.startswith('/') else (out_path.parent / url)
        size = image_size(f)
        if not size or not all(size):
            return tag
        return tag[:4] + f' width="{size[0]}" height="{size[1]}"' + tag[4:]
    return re.sub(r'<img\s[^>]*>', fix, html)


def fix_404(html):
    """GitHub Pages serveert 404.html op elk ontbrekend pad (ook /en/... of /a/b/c).
    Relatieve links breken daar, dus maak ze root-absoluut. Taalknoppen gaan naar de
    home van die taal (er is geen en/404.html), en de pagina hoort niet in Google."""
    def fix(m):
        attr, url = m.group(1), m.group(2)
        if not url or re.match(r'^(?:[a-z]+:|/|#|\{)', url):
            return m.group(0)
        return f'{attr}="/{url}"'
    html = re.sub(r'\b(href|src|data-cover|data-href|poster)="([^"]*)"', fix, html)
    for l in LANGS[1:]:
        html = html.replace(f'href="/{l}/404.html"', f'href="/{l}/"')
    # Geen canonical op de 404: die pagina hoort niet in de index
    html = re.sub(r'\n<link rel="canonical" href="[^"]*">', '', html)
    return html.replace('content="index, follow"', 'content="noindex"')

if __name__ == '__main__':
    import datetime
    for name, fn in PAGES.items():
        CURRENT = name
        out = fn()
        if name == '404.html':
            out = fix_404(out)
        (ROOT / name).write_text(img_dims(out, ROOT / name))
    for LANG in LANGS[1:]:
        (ROOT / LANG).mkdir(exist_ok=True)
        for name in PAGES:
            if name == '404.html' or not has_lang(LANG, name):
                continue
            CURRENT = name
            (ROOT / lang_path(LANG, name)).write_text(img_dims(localize(PAGES[name](), LANG), ROOT / lang_path(LANG, name)))
    LANG = 'nl'
    today = datetime.date.today().isoformat()
    locs = [n for n in PAGES if n != '404.html'] + [lang_path(l, n) for l in LANGS[1:] for n in PAGES if n != '404.html' and has_lang(l, n)]
    urls = ''.join(f'  <url><loc>{BASE}{n.replace("index.html", "")}</loc><lastmod>{today}</lastmod></url>\n'
                   for n in locs)
    (ROOT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /beheer/\n\nSitemap: {BASE}sitemap.xml\n')
    print('gebouwd:', len(PAGES), "pagina's +", len(locs) - len(PAGES) + 1, "vertaald + sitemap.xml + robots.txt")
