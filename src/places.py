"""Plaatsen voor de showkaart. Alleen plaatsen die zeker zijn; vraag Fenno voor de rest.
PLACES: sleutel -> (naam, breedte, lengte). SHOW_PLACE: begin van de shownaam in SHOWLOG -> sleutel."""

PLACES = {
    'landgraaf': ('Landgraaf', 50.905, 6.030),
    'gulpen': ('Gulpen', 50.815, 5.889),
    'brunssum': ('Brunssum', 50.947, 5.970),
    'ubachsberg': ('Ubachsberg', 50.855, 5.946),
    'bocholtz': ('Bocholtz', 50.817, 6.006),
    'simpelveld': ('Simpelveld', 50.834, 5.982),
    'echt': ('Echt', 51.104, 5.874),
    'schijndel': ('Schijndel', 51.620, 5.432),
    'hilvarenbeek': ('Hilvarenbeek', 51.486, 5.137),
    'erkelenz': ('Erkelenz', 51.080, 6.315),
}

SHOW_PLACE = {
    'Pinkpop': 'landgraaf',
    'Groëte Gulpener': 'gulpen',
    'Power Weekend Gulpen': 'gulpen',
    'Koning Carnaval Brunssum': 'brunssum',
    'Beachparty Brunssum': 'brunssum',
    'ZLF 2025': 'ubachsberg',
    'Sportclub': 'bocholtz',
    'Woeësj-Stock': 'simpelveld',
    'Pleinfeest Echt': 'echt',
    'Paaspop': 'schijndel',
    'Decibel Outdoor': 'hilvarenbeek',
    'Electrisize': 'erkelenz',
}
