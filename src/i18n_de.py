# Duitse vertalingen voor de rest van de site (alles buiten TR in i18n.py), december 2026.
# Losse stukken tekst (exact, na TR), uit i18n_de_seg.json: {tekst: Duits}.
import json as _json
from pathlib import Path as _Path
SEG_DE = _json.loads((_Path(__file__).parent / 'i18n_de_seg.json').read_text())

# Patronen voor herhalende teksten (fotobijschriften, tellers e.d.).
RE_DE = [
    (r'^(.+), foto (\d+)$', r'\1, Foto \2'),
    (r'^Foto (\d+) groot bekijken$', r'Foto \1 groß ansehen'),
    (r"^(\d+) foto's$", r'\1 Fotos'),
    (r'^1 foto$', '1 Foto'),
    (r'^(\d+) stappen$', r'\1 Schritte'),
    (r'^(\d+) aankomend$', r'\1 anstehend'),
    (r'^(\d+) vragen$', r'\1 Fragen'),
    (r'^(\d+) termen$', r'\1 Begriffe'),
    (r'^(\d+) jaar ', r'\1 Jahre '),
    (r' jaar\b', ' Jahre'),
    (r'Een project van MATRIX E\.I\.L\. voor ', 'Ein Projekt von MATRIX E.I.L. für '),
    (r'Een project van MATRIX E\.I\.L\.', 'Ein Projekt von MATRIX E.I.L.'),
    (r'\bFor (WE-AV|Stod|Bongers BLG|Spectrum AV|Djem LED Screens|DJEM LED|Heijnens Audio - Light - Vision)', r'Für \1'),
    (r'\| Project \|', '| Projekt |'),
    (r'^Test (.+)<br><em>als eerste\.</em>$', r'Teste \1<br><em>als Erste:r.</em>'),
    (r'^Waar staat<br><em>(.+)\?</em>$', r'Wo steht<br><em>\1?</em>'),
    (r'^Zo voelt<br><em>(.+)\.</em>$', r'So fühlt sich<br><em>\1 an.</em>'),
]
