"""ARGUS changelog voor argus-roadmap.html. Nieuwste bovenaan.
(datum JJJJ-MM-DD, tool-sleutel uit ARGUS_TOOLS, tekst NL, tekst EN)
Voeg alleen dingen toe die echt gebeurd zijn."""

ARGUS_LOG = [
    ('2026-11-25', 'metron', 'Beta-aanmelding geopend: operators kunnen zich aanmelden om METRON als eerste te testen.',
     'Beta sign-up opened: operators can sign up to test METRON first.'),
    ('2026-11-10', 'metron', 'Veldtest op Aod òp Nuj 2026 in Heerlen: METRON draaide live naast de lichttafel.',
     'Field test at Aod òp Nuj 2026 in Heerlen: METRON ran live next to the lighting desk.'),
]

# Zelfde indeling als de roadmap op argus.html. Waar staat elke tool nu? (sleutel -> fase-index in ROADMAP_STAGES). Overschrijft de status uit ARGUS_TOOLS.
ROADMAP_STAGE_OF = {'hyperion': 0, 'treehouse': 1, 'tartarus': 1, 'kanon': 1, 'visual': 1,
                    'axis': 2, 'horos': 2, 'chronos': 3, 'bifrost': 3, 'iris': 3, 'metron': 4}
