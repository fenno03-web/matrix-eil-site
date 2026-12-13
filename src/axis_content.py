"""Teksten van de AXIS-productpagina (argus-axis.html). Elke tekst is (Nederlands, Engels, Duits).
Alles wat hier staat is nagekeken in de AXIS-code; zet er geen functies bij die AXIS niet heeft."""

TITLE = ('ARGUS AXIS · planning- en verhuursoftware voor events | MATRIX E.I.L.',
         'ARGUS AXIS · planning and rental software for events | MATRIX E.I.L.',
         'ARGUS AXIS · Planungs- und Vermietsoftware für Events | MATRIX E.I.L.')
META = ('ARGUS AXIS is planning- en verhuursoftware voor de evenementenbranche. Van aanvraag tot factuur, met riders die zichzelf lezen, een netwerk van collega-verhuurders, laadplan met tol en milieuzones, en schermen en accreditatie op de showdag.',
        'ARGUS AXIS is planning and rental software for the events industry. From request to invoice, with riders that read themselves, a network of fellow rental companies, load plans with tolls and emission zones, and screens and accreditation on show day.',
        'ARGUS AXIS ist Planungs- und Vermietsoftware für die Veranstaltungsbranche. Von der Anfrage bis zur Rechnung, mit Ridern, die sich selbst lesen, einem Netzwerk befreundeter Vermieter, Ladeplan mit Maut und Umweltzonen sowie Screens und Akkreditierung am Showtag.')

H1 = ('Van aanvraag tot factuur. <em>En de show ertussen.</em>',
      'From request to invoice. <em>And the show in between.</em>',
      'Von der Anfrage bis zur Rechnung. <em>Und die Show dazwischen.</em>')
LEAD = ('ARGUS AXIS is planning- en verhuursoftware voor de evenementenbranche. Projecten, materiaal, crew, transport en financiën in één systeem. Gebouwd door mensen die zelf verhuren en op de vloer staan, en daarom gaat het verder waar andere pakketten ophouden.',
        'ARGUS AXIS is planning and rental software for the events industry. Projects, equipment, crew, transport and finance in one system. Built by people who rent out gear and work the floor themselves, which is why it keeps going where other packages stop.',
        'ARGUS AXIS ist Planungs- und Vermietsoftware für die Veranstaltungsbranche. Projekte, Material, Crew, Transport und Finanzen in einem System. Gebaut von Leuten, die selbst vermieten und auf der Fläche stehen, und deshalb geht es dort weiter, wo andere Pakete aufhören.')
CTA_DEMO = ('Vraag een demo aan', 'Request a demo', 'Demo anfragen')
CTA_MORE = ('Wat AXIS anders doet', 'What AXIS does differently', 'Was AXIS anders macht')
SHOT_NOTE = ('Echte schermen uit AXIS, met demogegevens.', 'Real AXIS screens, with demo data.', 'Echte Bildschirme aus AXIS, mit Demodaten.')
ENLARGE = ('Groot bekijken', 'View large', 'Groß ansehen')

FACTS = [
    (('4 talen', '4 languages', '4 Sprachen'), ('Nederlands, Engels, Duits en Frans', 'Dutch, English, German and French', 'Niederländisch, Englisch, Deutsch und Französisch')),
    (('Overal', 'Everywhere', 'Überall'), ('Kantoor, telefoon en magazijnscanner', 'Office, phone and warehouse scanner', 'Büro, Handy und Lagerscanner')),
    (('Overstappen', 'Switching', 'Umsteigen'), ('Import uit Rentman en CSV', 'Import from Rentman and CSV', 'Import aus Rentman und CSV')),
    (('Veilig', 'Secure', 'Sicher'), ('Rechten per rol, tweestapsverificatie', 'Permissions per role, two-step verification', 'Rechte pro Rolle, Zwei-Faktor-Anmeldung')),
]

# ---------------------------------------------------------------- Q2: waar AXIS verder gaat
Q2_NAME = ('Verder dan verhuur', 'Beyond rental', 'Mehr als Vermietung')
Q2_TITLE = ('Zeven dingen die je<br>elders <em>mist.</em>', 'Seven things you<br>miss <em>elsewhere.</em>', 'Sieben Dinge, die<br>woanders <em>fehlen.</em>')
Q2_LEAD = ('Projecten, paklijsten en facturen heeft iedereen. Dit is waar AXIS je werk uit handen neemt.',
           'Everyone has projects, pack lists and invoices. This is where AXIS takes work off your hands.',
           'Projekte, Packlisten und Rechnungen hat jeder. Hier nimmt dir AXIS die Arbeit ab.')

# (afbeelding, bestandsnaam in de venstertitel, kop, zin, punten)
BIG = [
    ('riders', 'riders',
     ('Rider erin, materiaallijst eruit.', 'Rider in, equipment list out.', 'Rider rein, Materialliste raus.'),
     ('Sleep de rider van de artiest in het project. AXIS leest de PDF of foto, legt elke eis naast je eigen catalogus en jij vinkt aan wat klopt.',
      'Drop the artist’s rider into the project. AXIS reads the PDF or photo, matches every requirement to your own catalogue and you tick what is right.',
      'Zieh den Rider des Künstlers ins Projekt. AXIS liest das PDF oder Foto, legt jede Anforderung neben deinen eigenen Katalog und du hakst ab, was stimmt.'),
     [('Elke eis met het letterlijke citaat uit de rider erbij', 'Every requirement with the literal quote from the rider', 'Jede Anforderung mit dem wörtlichen Zitat aus dem Rider'),
      ('Nieuwe versie van de rider? Je ziet precies wat er veranderd is', 'New rider version? You see exactly what changed', 'Neue Rider-Version? Du siehst genau, was sich geändert hat'),
      ('Open punten blijven staan tot ze geregeld zijn', 'Open items stay visible until they are sorted', 'Offene Punkte bleiben stehen, bis sie erledigt sind')]),
    ('zoeken-detail', 'netwerk',
     ('Tekort? Je collega’s hebben het.', 'Short on gear? Your colleagues have it.', 'Fehlbestand? Deine Kollegen haben es.'),
     ('Koppel bevriende verhuurders die ook AXIS gebruiken. Bij een tekort zoek je direct in hun vrije voorraad en vraag je met één klik aan. Geen belrondje meer.',
      'Link fellow rental companies that also use AXIS. When you are short, search their free stock and request it with one click. No more ringing round.',
      'Verbinde befreundete Vermieter, die auch AXIS nutzen. Bei einem Fehlbestand suchst du direkt in ihrem freien Bestand und fragst mit einem Klick an. Kein Herumtelefonieren mehr.'),
     [('Jij bepaalt welk materiaal je deelt en voor welke prijs', 'You decide which equipment you share and at what price', 'Du bestimmst, welches Material du teilst und zu welchem Preis'),
      ('Bevestigd is meteen een inhuurregel in je project', 'Once confirmed it is a sub-hire line in your project', 'Bestätigt ist es sofort eine Zumietposition in deinem Projekt'),
      ('Partners zien nooit je klanten of je projecten', 'Partners never see your clients or your projects', 'Partner sehen nie deine Kunden oder deine Projekte')]),
    ('transport', 'transport',
     ('Past het in de bus? AXIS weet het.', 'Does it fit in the van? AXIS knows.', 'Passt es in den Bus? AXIS weiß es.'),
     ('Het laadplan rekent met gewicht en volume van alles wat op de paklijst staat, per voertuig. De route erbij, met vertrektijd, tol en milieuzones.',
      'The load plan works with the weight and volume of everything on the pack list, per vehicle. Add the route, with departure time, tolls and emission zones.',
      'Der Ladeplan rechnet mit Gewicht und Volumen von allem, was auf der Packliste steht, pro Fahrzeug. Dazu die Route, mit Abfahrtszeit, Maut und Umweltzonen.'),
     [('Laadvermogen en laadruimte per wagen uit je eigen wagenpark', 'Payload and cargo space per vehicle from your own fleet', 'Nutzlast und Laderaum pro Fahrzeug aus deinem eigenen Fuhrpark'),
      ('Vrachtwagentol per rit meegerekend in de kosten', 'Truck toll per trip included in the costs', 'Lkw-Maut pro Fahrt in den Kosten berücksichtigt'),
      ('Waarschuwing als een wagen een milieuzone niet in mag', 'A warning when a vehicle is not allowed into an emission zone', 'Warnung, wenn ein Fahrzeug nicht in eine Umweltzone darf')]),
    ('magazijnbord', 'magazijn',
     ('Het magazijn op één bord.', 'The warehouse on one board.', 'Das Lager auf einem Board.'),
     ('Te pakken, klaar, op locatie, retour verwacht, te laat. Elke klus is een kaart die vanzelf opschuift als er gescand wordt. Hang het op een scherm in de loods.',
      'To pack, ready, on location, return expected, overdue. Every job is a card that moves by itself as items are scanned. Put it on a screen in the warehouse.',
      'Zu packen, fertig, vor Ort, Rückgabe erwartet, überfällig. Jeder Job ist eine Karte, die von selbst weiterrückt, wenn gescannt wird. Häng es auf einen Bildschirm in der Halle.'),
     [('Scannen met telefoon of scanner, ook zonder internet', 'Scan with a phone or scanner, even without internet', 'Scannen mit Handy oder Scanner, auch ohne Internet'),
      ('Een kist scannen neemt de inhoud mee', 'Scanning a case takes its contents along', 'Eine Kiste scannen nimmt den Inhalt mit'),
      ('Paklijst afwerken met je stem als je handen vol zijn', 'Work the pack list by voice when your hands are full', 'Packliste per Sprache abarbeiten, wenn die Hände voll sind')]),
]

# Drie onderdelen zonder schermafbeelding, als smalle kolommen
SMALL = [
    (('AI die het werk doet', 'AI that does the work', 'KI, die die Arbeit macht'),
     ('Plak een e-mail of offerteaanvraag en AXIS zet er een conceptproject van klaar: gegevens, materiaal, crew en open vragen. Jij controleert, dan pas staat het erin. Heimdall, de eigen assistent van ARGUS, draait op je eigen pc. Werk je liever met Claude of ChatGPT, dan koppel je AXIS daaraan.',
      'Paste an email or quote request and AXIS prepares a draft project: details, equipment, crew and open questions. You check it, and only then is it saved. Heimdall, ARGUS’s own assistant, runs on your own PC. Prefer Claude or ChatGPT? Connect AXIS to those.',
      'Füg eine E-Mail oder Angebotsanfrage ein und AXIS bereitet ein Entwurfsprojekt vor: Daten, Material, Crew und offene Fragen. Du prüfst, erst dann wird gespeichert. Heimdall, der eigene Assistent von ARGUS, läuft auf deinem eigenen PC. Arbeitest du lieber mit Claude oder ChatGPT, verbindest du AXIS damit.')),
    (('De showdag zit erin', 'Show day is built in', 'Der Showtag ist dabei'),
     ('Andere pakketten stoppen bij de magazijndeur. AXIS stuurt met LIVE de schermen op je evenement aan, met afspeellijsten en bewijs van vertoning voor sponsors. Accreditatie regelt passen, gasten, maaltijden en scannen bij de ingang, ook voor kleinere evenementen.',
      'Other packages stop at the warehouse door. With LIVE, AXIS drives the screens at your event, with playlists and proof of play for sponsors. Accreditation handles passes, guests, meals and scanning at the entrance, for smaller events too.',
      'Andere Pakete hören an der Lagertür auf. AXIS steuert mit LIVE die Screens auf deinem Event, mit Playlists und Ausspielnachweis für Sponsoren. Die Akkreditierung regelt Pässe, Gäste, Mahlzeiten und Scannen am Eingang, auch für kleinere Events.')),
    (('Crew is geen regel in een tabel', 'Crew is not a row in a table', 'Crew ist keine Zeile in einer Tabelle'),
     ('Uitnodigen via WhatsApp, open diensten waar crew zelf op reageert, en een callsheet met draaiboek, route en weer op de telefoon. Wordt het iemand te veel, dan kan die dat met één tik laten weten.',
      'Invite through WhatsApp, open shifts crew can respond to themselves, and a call sheet with running order, route and weather on their phone. If it gets too much for someone, they can say so with one tap.',
      'Einladen per WhatsApp, offene Schichten, auf die die Crew selbst reagiert, und ein Callsheet mit Ablaufplan, Route und Wetter auf dem Handy. Wird es jemandem zu viel, meldet er das mit einem Tipp.')),
]

# ---------------------------------------------------------------- Q3: vergelijking
Q3_NAME = ('Het verschil', 'The difference', 'Der Unterschied')
Q3_TITLE = ('Dezelfde klus,<br><em>minder werk.</em>', 'Same job,<br><em>less work.</em>', 'Derselbe Job,<br><em>weniger Arbeit.</em>')
CMP_HEAD = (('Moment', 'Moment', 'Moment'), ('Zo gaat het vaak', 'How it often goes', 'So läuft es oft'), ('Zo gaat het in AXIS', 'How it goes in AXIS', 'So läuft es in AXIS'))
CMP = [
    (('Er komt een aanvraag binnen', 'A request comes in', 'Eine Anfrage kommt rein'),
     ('Mail lezen en alles overtypen in een nieuw project', 'Read the email and retype everything into a new project', 'Mail lesen und alles in ein neues Projekt abtippen'),
     ('Mail plakken, conceptproject controleren, klaar', 'Paste the email, check the draft project, done', 'Mail einfügen, Entwurfsprojekt prüfen, fertig')),
    (('De artiest stuurt een rider', 'The artist sends a rider', 'Der Künstler schickt einen Rider'),
     ('PDF naast je scherm, regel voor regel zoeken', 'PDF next to your screen, searching line by line', 'PDF neben dem Bildschirm, Zeile für Zeile suchen'),
     ('Rider wordt gelezen en gekoppeld aan je catalogus', 'The rider is read and matched to your catalogue', 'Rider wird gelesen und mit deinem Katalog verknüpft')),
    (('Je komt materiaal tekort', 'You are short on equipment', 'Dir fehlt Material'),
     ('Collega’s bellen en appen tot iemand het heeft', 'Phone and message colleagues until someone has it', 'Kollegen anrufen und anschreiben, bis es jemand hat'),
     ('Zoeken in de vrije voorraad van je partners', 'Search your partners’ free stock', 'Im freien Bestand deiner Partner suchen')),
    (('De wagen moet geladen', 'The truck needs loading', 'Der Wagen muss geladen werden'),
     ('Op gevoel, en hopen dat het past', 'By feel, hoping it fits', 'Nach Gefühl und hoffen, dass es passt'),
     ('Laadplan op gewicht en volume, met tol en milieuzones', 'Load plan by weight and volume, with tolls and emission zones', 'Ladeplan nach Gewicht und Volumen, mit Maut und Umweltzonen')),
    (('Het is showdag', 'It is show day', 'Es ist Showtag'),
     ('De software houdt op bij de paklijst', 'The software ends at the pack list', 'Die Software hört bei der Packliste auf'),
     ('Schermen, accreditatie en callsheets lopen door', 'Screens, accreditation and call sheets carry on', 'Screens, Akkreditierung und Callsheets laufen weiter')),
    (('Het project is voorbij', 'The project is over', 'Das Projekt ist vorbei'),
     ('Factuur eruit en door naar het volgende', 'Send the invoice and on to the next', 'Rechnung raus und weiter zum nächsten'),
     ('Nacalculatie, terugblik en een start voor de volgende editie', 'Final costing, a review and a head start on the next edition', 'Nachkalkulation, Rückblick und ein Start für die nächste Ausgabe')),
    (('Je begint met nieuwe software', 'You start with new software', 'Du fängst mit neuer Software an'),
     ('Wekenlang inrichten en een training plannen', 'Weeks of setup and booking a training', 'Wochenlang einrichten und eine Schulung planen'),
     ('Startgids, demogegevens en je oude data importeren', 'A start guide, demo data and an import of your old data', 'Startanleitung, Demodaten und deine alten Daten importieren')),
]

# ---------------------------------------------------------------- Q4: alles in beeld
Q4_NAME = ('In beeld', 'On screen', 'Im Bild')
Q4_TITLE = ('De basis staat<br><em>als een huis.</em>', 'The basics are<br><em>rock solid.</em>', 'Die Basis steht<br><em>felsenfest.</em>')
Q4_LEAD = ('Klik door de schermen. Dit is de software zelf, geen tekening.', 'Click through the screens. This is the software itself, not a drawing.', 'Klick dich durch die Bildschirme. Das ist die Software selbst, keine Zeichnung.')
TOUR = [
    ('dashboard', ('Dashboard', 'Dashboard', 'Dashboard'), ('Elke ochtend in één oogopslag wat er speelt.', 'Every morning, what is going on at a glance.', 'Jeden Morgen auf einen Blick, was ansteht.')),
    ('projecten', ('Projecten', 'Projects', 'Projekte'), ('Van aanvraag tot afgerond, met subprojecten en voortgang.', 'From request to completed, with sub-projects and progress.', 'Von der Anfrage bis abgeschlossen, mit Teilprojekten und Fortschritt.')),
    ('materiaal', ('Materiaal per project', 'Equipment per project', 'Material pro Projekt'), ('Live beschikbaarheid en slimme suggesties voor kabels en toebehoren.', 'Live availability and smart suggestions for cables and accessories.', 'Live-Verfügbarkeit und smarte Vorschläge für Kabel und Zubehör.')),
    ('personeel', ('Crew per project', 'Crew per project', 'Crew pro Projekt'), ('Functies met tijden, uitnodigen, en per persoon instellen wat iemand ziet.', 'Roles with times, invitations, and per person what they get to see.', 'Funktionen mit Zeiten, Einladungen und pro Person einstellen, was jemand sieht.')),
    ('planner', ('Planner', 'Planner', 'Planer'), ('Mensen, voertuigen en projecten op één tijdlijn, met conflicten in beeld.', 'People, vehicles and projects on one timeline, with conflicts visible.', 'Leute, Fahrzeuge und Projekte auf einer Zeitleiste, Konflikte sichtbar.')),
    ('agenda', ('Agenda', 'Calendar', 'Kalender'), ('Het hele bedrijf in één kalender, gekoppeld aan Google of Outlook.', 'The whole company in one calendar, linked to Google or Outlook.', 'Die ganze Firma in einem Kalender, verknüpft mit Google oder Outlook.')),
    ('tekorten', ('Tekorten', 'Shortages', 'Fehlbestände'), ('Per artikel en periode, vóórdat het misgaat. Direct inhuren vanuit het tekort.', 'Per item and period, before it goes wrong. Sub-hire straight from the shortage.', 'Pro Artikel und Zeitraum, bevor es schiefgeht. Direkt zumieten aus dem Fehlbestand.')),
    ('catalogus', ('Materialen', 'Equipment', 'Material'), ('Mappen, sets en flightcases, met barcodes, serienummers, keuring en schade.', 'Folders, sets and flight cases, with barcodes, serial numbers, inspections and damage.', 'Ordner, Sets und Flightcases, mit Barcodes, Seriennummern, Prüfung und Schäden.')),
    ('offertes', ('Offertes', 'Quotes', 'Angebote'), ('Snel naar een nette offerte die de klant online tekent.', 'Quickly to a tidy quote the client signs online.', 'Schnell zum sauberen Angebot, das der Kunde online unterschreibt.')),
    ('sjablonen', ('Eigen huisstijl', 'Your own branding', 'Eigenes Design'), ('Kies een stijl, zet je logo en kleuren erin, en elk document klopt.', 'Pick a style, add your logo and colours, and every document is right.', 'Wähl einen Stil, setz Logo und Farben ein, und jedes Dokument stimmt.')),
    ('factuur', ('Facturen', 'Invoices', 'Rechnungen'), ('Van offerte naar factuur zonder overtypen. E-factuur, herinneringen en online betalen.', 'From quote to invoice without retyping. E-invoice, reminders and online payment.', 'Vom Angebot zur Rechnung ohne Abtippen. E-Rechnung, Mahnungen und Online-Zahlung.')),
    ('inhuur', ('Inhuur', 'Sub-hire', 'Zumietung'), ('Bijhuren per project, met kosten, status en retour.', 'Sub-hire per project, with costs, status and returns.', 'Zumieten pro Projekt, mit Kosten, Status und Rückgabe.')),
    ('partners', ('Verhuurdersnetwerk', 'Rental network', 'Vermieter-Netzwerk'), ('Collega-verhuurders koppelen met een uitnodigingscode.', 'Link fellow rental companies with an invitation code.', 'Befreundete Vermieter per Einladungscode verbinden.')),
    ('aanvragen', ('Aanvragen van partners', 'Partner requests', 'Anfragen von Partnern'), ('Verhuren aan collega’s: accepteren of afwijzen in één overzicht.', 'Renting to colleagues: accept or decline in one overview.', 'An Kollegen vermieten: annehmen oder ablehnen in einer Übersicht.')),
    ('medewerkers', ('Medewerkers', 'Staff', 'Mitarbeiter'), ('Vaste crew en freelancers, met vaardigheden, uren en onkosten.', 'Permanent crew and freelancers, with skills, hours and expenses.', 'Feste Crew und Freelancer, mit Fähigkeiten, Stunden und Spesen.')),
    ('voertuigen', ('Voertuigen', 'Vehicles', 'Fahrzeuge'), ('Je wagenpark met laadvermogen, volume, kenteken en APK.', 'Your fleet with payload, volume, licence plate and inspection date.', 'Dein Fuhrpark mit Nutzlast, Volumen, Kennzeichen und TÜV.')),
]
MORE_HEAD = ('Zit er ook in', 'Also included', 'Auch dabei')
MORE = [
    ('Crew-app op de telefoon', 'Crew app on the phone', 'Crew-App auf dem Handy'),
    ('Klantportaal met online tekenen', 'Client portal with online signing', 'Kundenportal mit Online-Unterschrift'),
    ('Aanvraagformulier voor je eigen website', 'Request form for your own website', 'Anfrageformular für deine eigene Website'),
    ('Tijdregistratie en onkosten', 'Time tracking and expenses', 'Zeiterfassung und Spesen'),
    ('Zelffacturatie voor freelancers', 'Self-billing for freelancers', 'Gutschriftverfahren für Freelancer'),
    ('Prijsafspraken per klant', 'Price agreements per client', 'Preisvereinbarungen pro Kunde'),
    ('Keuringen, onderhoud en schade', 'Inspections, maintenance and damage', 'Prüfungen, Wartung und Schäden'),
    ('Voorraadtelling met de scanner', 'Stock counts with the scanner', 'Inventur mit dem Scanner'),
    ('Meerdere magazijnen en bedrijven', 'Multiple warehouses and companies', 'Mehrere Lager und Firmen'),
    ('Plattegronden bij je locaties', 'Floor plans with your venues', 'Grundrisse bei deinen Locations'),
    ('Weersverwachting bij buitenlocaties', 'Weather forecast for outdoor venues', 'Wettervorhersage für Außenlocations'),
    ('CO₂-rapport per project', 'CO₂ report per project', 'CO₂-Bericht pro Projekt'),
    ('Statistieken, benutting en prijsadvies', 'Statistics, utilisation and price advice', 'Statistiken, Auslastung und Preisempfehlung'),
    ('Afschrijving van je materiaal', 'Depreciation of your equipment', 'Abschreibung deines Materials'),
    ('Eigen invoervelden', 'Custom fields', 'Eigene Eingabefelder'),
    ('Al je gegevens exporteren', 'Export all your data', 'Alle deine Daten exportieren'),
]

# ---------------------------------------------------------------- Q5: ecosysteem
Q5_NAME = ('Ecosysteem', 'Ecosystem', 'Ökosystem')
Q5_TITLE = ('Van kantoor<br><em>tot FOH.</em>', 'From office<br><em>to FOH.</em>', 'Vom Büro<br><em>bis FOH.</em>')
Q5_LEAD = ('AXIS is het kantoor van ARGUS Systems. Voor de vloer bouwen we losse tools met hetzelfde team en dezelfde logica. Je neemt wat je nodig hebt.',
           'AXIS is the office of ARGUS Systems. For the floor we build separate tools with the same team and the same logic. You take what you need.',
           'AXIS ist das Büro von ARGUS Systems. Für die Fläche bauen wir eigene Tools mit demselben Team und derselben Logik. Du nimmst, was du brauchst.')
PHASES = [('Aanvraag', 'Request', 'Anfrage'), ('Planning', 'Planning', 'Planung'), ('Magazijn', 'Warehouse', 'Lager'),
          ('Transport', 'Transport', 'Transport'), ('Show', 'Show', 'Show'), ('Factuur', 'Invoice', 'Rechnung')]
# Wat AXIS in elke fase doet (zelfde volgorde als PHASES)
AXIS_DOES = [('Mail of rider wordt een project', 'Email or rider becomes a project', 'Mail oder Rider wird zum Projekt'),
             ('Materiaal, crew en tekorten', 'Equipment, crew and shortages', 'Material, Crew und Fehlbestände'),
             ('Bord, paklijst en scannen', 'Board, pack list and scanning', 'Board, Packliste und Scannen'),
             ('Laadplan, route en tol', 'Load plan, route and tolls', 'Ladeplan, Route und Maut'),
             ('Schermen, passen en callsheets', 'Screens, passes and call sheets', 'Screens, Pässe und Callsheets'),
             ('Factuur en nacalculatie', 'Invoice and final costing', 'Rechnung und Nachkalkulation')]
AXIS_SPAN = ('AXIS loopt de hele productie mee', 'AXIS runs through the whole production', 'AXIS begleitet die ganze Produktion')
# (slug in ARGUS_TOOLS, eerste fase (1-6), aantal fasen, rol)
ECO = [
    ('horos', 4, 1, ('Route die je doorrijhoogte kent', 'A route that knows your vehicle height', 'Route, die deine Durchfahrtshöhe kennt')),
    ('chronos', 5, 1, ('Eén klok voor regie, backstage en FOH', 'One clock for show control, backstage and FOH', 'Eine Uhr für Regie, Backstage und FOH')),
    ('metron', 5, 1, ('Het tempo van de DJ in je lichttafel', 'The DJ’s tempo in your lighting desk', 'Das Tempo des DJs in deinem Lichtpult')),
    ('cerberus', 5, 1, ('Waakt over je productienetwerk', 'Watches over your production network', 'Wacht über dein Produktionsnetzwerk')),
]
ECO_HEIMDALL = ('HEIMDALL', ('De assistent van ARGUS. Kijkt mee in AXIS en in de showtools, op je eigen pc.',
                             'The ARGUS assistant. Looks along in AXIS and the show tools, on your own PC.',
                             'Der Assistent von ARGUS. Schaut in AXIS und den Show-Tools mit, auf deinem eigenen PC.'))
ECO_ALL = ('Alle ARGUS-tools', 'All ARGUS tools', 'Alle ARGUS-Tools')
ECO_NOTE = ('De status per tool staat op de eigen pagina. Koppelingen tussen de tools komen stap voor stap beschikbaar.',
            'Each tool’s status is on its own page. Links between the tools become available step by step.',
            'Den Status jedes Tools findest du auf dessen Seite. Verknüpfungen zwischen den Tools kommen Schritt für Schritt.')

# ---------------------------------------------------------------- Q6: demo
Q6_NAME = ('Demo', 'Demo', 'Demo')
Q6_TC = ('Persoonlijk', 'In person', 'Persönlich')
Q6_TITLE = ('Zie het met<br><em>je eigen klus.</em>', 'See it with<br><em>your own job.</em>', 'Sieh es mit<br><em>deinem eigenen Job.</em>')
Q6_LEAD = ('Geen verkooppraatje. We lopen samen door een project zoals jij ze draait, en je hoort eerlijk wat AXIS wel en nog niet kan.',
           'No sales pitch. We walk through a project the way you run them, and you hear honestly what AXIS can and cannot do yet.',
           'Kein Verkaufsgespräch. Wir gehen gemeinsam durch ein Projekt, wie du es fährst, und du hörst ehrlich, was AXIS kann und was noch nicht.')
STEPS = [
    ('Vraag een demo aan met dit formulier.', 'Request a demo with this form.', 'Frag mit diesem Formular eine Demo an.'),
    ('We nemen persoonlijk contact op en plannen een moment.', 'We get in touch personally and pick a time.', 'Wir melden uns persönlich und vereinbaren einen Termin.'),
    ('Je krijgt een eigen omgeving met demogegevens om zelf te proberen.', 'You get your own environment with demo data to try it yourself.', 'Du bekommst eine eigene Umgebung mit Demodaten zum Ausprobieren.'),
    ('Bevalt het, dan importeren we je materiaal, klanten en crew.', 'If you like it, we import your equipment, clients and crew.', 'Gefällt es dir, importieren wir dein Material, deine Kunden und deine Crew.'),
]
ALT = (('Liever direct contact?', 'Prefer direct contact?', 'Lieber direkt Kontakt?'), ('of', 'or', 'oder'), ('mail', 'email', 'Mail'))
WA_TEXT = ('Hoi! Ik wil graag een demo van ARGUS AXIS.', 'Hi! I would like a demo of ARGUS AXIS.', 'Hallo! Ich hätte gern eine Demo von ARGUS AXIS.')
LOGIN = (('Al klant?', 'Already a customer?', 'Schon Kunde?'), ('Inloggen bij AXIS', 'Log in to AXIS', 'Bei AXIS anmelden'))

F = {
    'name': ('Naam', 'Name', 'Name'), 'mail': ('E-mail', 'Email', 'E-Mail'), 'company': ('Bedrijf', 'Company', 'Firma'),
    'phone': ('Telefoon', 'Phone', 'Telefon'), 'opt': ('optioneel', 'optional', 'optional'),
    'now': ('Waar werk je nu mee?', 'What do you use now?', 'Womit arbeitest du jetzt?'), 'pick': ('Kies', 'Choose', 'Wählen'),
    'now_opts': [('Rentman', 'Rentman', 'Rentman'), ('Andere verhuursoftware', 'Other rental software', 'Andere Vermietsoftware'),
                 ('Excel of papier', 'Excel or paper', 'Excel oder Papier'), ('Nog niets', 'Nothing yet', 'Noch nichts')],
    'size': ('Hoeveel mensen op kantoor en in het magazijn?', 'How many people in the office and warehouse?', 'Wie viele Leute im Büro und im Lager?'),
    'size_opts': ['1-2', '3-5', '6-15', '16+'],
    'want': ('Wat wil je vooral zien?', 'What do you most want to see?', 'Was möchtest du vor allem sehen?'),
    'want_ph': ('bijv. riders, laadplan, crew, facturen', 'e.g. riders, load plan, crew, invoices', 'z. B. Rider, Ladeplan, Crew, Rechnungen'),
    'ok': ('Je mag me mailen of bellen over deze demo. Mijn gegevens worden alleen hiervoor gebruikt', 'You may email or call me about this demo. My details are only used for this',
           'Ihr dürft mich wegen dieser Demo anmailen oder anrufen. Meine Daten werden nur dafür verwendet'),
    'privacy': ('privacy', 'privacy', 'Datenschutz'),
    'send': ('Vraag de demo aan', 'Request the demo', 'Demo anfragen'),
    'subject': ('Demo-aanvraag AXIS · ARGUS Systems', 'Demo request AXIS · ARGUS Systems', 'Demo-Anfrage AXIS · ARGUS Systems'),
    'sending': ('Versturen…', 'Sending…', 'Wird gesendet…'),
    'done': ('<b>Aangevraagd.</b> Bedankt! We nemen persoonlijk contact met je op.', '<b>Requested.</b> Thank you! We will get in touch with you personally.',
             '<b>Angefragt.</b> Danke! Wir melden uns persönlich bei dir.'),
    'fail': ('Versturen lukte niet.', 'Sending failed.', 'Senden hat nicht geklappt.'),
    'fail_link': ('Stuur je aanvraag per mail', 'Send your request by email', 'Schick deine Anfrage per Mail'),
    'fail_tail': (', dan staat alles er al in.', ', everything is already filled in.', ', dann steht schon alles drin.'),
}

# ---------------------------------------------------------------- Veelgestelde vragen (boven de demo-aanvraag)
FAQ_NAME = ('Vragen', 'Questions', 'Fragen')
FAQ_TITLE = ('Wat je wilt<br><em>weten.</em>', 'What you want<br><em>to know.</em>', 'Was du wissen<br><em>willst.</em>')
FAQ = [
    (('Kan ik overstappen vanuit Rentman?', 'Can I switch from Rentman?', 'Kann ich von Rentman umsteigen?'),
     ('Ja. AXIS haalt je account rechtstreeks op uit Rentman: mappen, materiaal, sets, accessoires, serienummers, voorraad en foto’s, en als je wilt ook relaties, contactpersonen, medewerkers en voertuigen. Kom je ergens anders vandaan, dan importeer je via CSV.',
      'Yes. AXIS fetches your account straight from Rentman: folders, equipment, sets, accessories, serial numbers, stock and photos, and if you like also contacts, contact persons, staff and vehicles. Coming from somewhere else? Import through CSV.',
      'Ja. AXIS holt dein Konto direkt aus Rentman: Ordner, Material, Sets, Zubehör, Seriennummern, Bestand und Fotos, auf Wunsch auch Kontakte, Ansprechpartner, Mitarbeiter und Fahrzeuge. Kommst du von woanders, importierst du per CSV.')),
    (('Wat kost AXIS?', 'What does AXIS cost?', 'Was kostet AXIS?'),
     ('AXIS werkt met een licentie per module, dus je betaalt voor wat je gebruikt. Wat dat voor jouw bedrijf betekent, hoor je in de demo.',
      'AXIS is licensed per module, so you pay for what you use. What that means for your company, you hear in the demo.',
      'AXIS wird pro Modul lizenziert, du zahlst also für das, was du nutzt. Was das für deine Firma bedeutet, erfährst du in der Demo.')),
    (('Waar staan mijn gegevens?', 'Where is my data stored?', 'Wo liegen meine Daten?'),
     ('In een datacenter in de EU (Frankfurt). Rechten stel je per rol in, tweestapsverificatie kun je voor iedereen verplichten, en je exporteert al je gegevens zelf wanneer je wilt.',
      'In a data centre in the EU (Frankfurt). You set permissions per role, can make two-step verification mandatory for everyone, and export all your data yourself whenever you want.',
      'In einem Rechenzentrum in der EU (Frankfurt). Rechte stellst du pro Rolle ein, die Zwei-Faktor-Anmeldung kannst du für alle zur Pflicht machen, und du exportierst alle deine Daten selbst, wann du willst.')),
    (('Werkt het op de telefoon en zonder internet?', 'Does it work on a phone and without internet?', 'Läuft es auf dem Handy und ohne Internet?'),
     ('AXIS draait in de browser en zet je als app op je telefoon of tablet. Scannen in het magazijn gaat door als de verbinding wegvalt en wordt daarna bijgewerkt.',
      'AXIS runs in the browser and installs as an app on your phone or tablet. Scanning in the warehouse carries on when the connection drops and syncs afterwards.',
      'AXIS läuft im Browser und lässt sich als App auf Handy oder Tablet installieren. Das Scannen im Lager läuft weiter, wenn die Verbindung abbricht, und wird danach abgeglichen.')),
    (('Beslist de AI dingen zonder mij?', 'Does the AI decide things without me?', 'Entscheidet die KI ohne mich?'),
     ('Nee. De AI zet een concept klaar en laat zien waar het vandaan komt. Er staat pas iets in je project als jij het hebt goedgekeurd. Je kunt AXIS ook helemaal zonder AI gebruiken.',
      'No. The AI prepares a draft and shows where it came from. Nothing lands in your project until you have approved it. You can also use AXIS without AI altogether.',
      'Nein. Die KI bereitet einen Entwurf vor und zeigt, woher er stammt. In deinem Projekt steht erst etwas, wenn du es freigegeben hast. Du kannst AXIS auch ganz ohne KI nutzen.')),
    (('Heb ik de andere ARGUS-tools nodig?', 'Do I need the other ARGUS tools?', 'Brauche ich die anderen ARGUS-Tools?'),
     ('Nee. AXIS staat op zichzelf. De showtools zijn er voor wie ook op de vloer met ARGUS wil werken.',
      'No. AXIS stands on its own. The show tools are there for those who also want to work with ARGUS on the floor.',
      'Nein. AXIS steht für sich. Die Show-Tools sind für alle da, die auch auf der Fläche mit ARGUS arbeiten wollen.')),
]
