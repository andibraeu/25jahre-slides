# Inhaltsübersicht

Stand: Dezember 2026. Grundlage ist eine Sichtung von gut einem Dutzend älterer Freifunk-Talks von Andi (2013–2023). Viele davon überschneiden sich stark. Die Tabelle unten zeigt, was wir übernehmen können und was neu geschrieben werden muss.

## Zielgruppen

1. **Tech-Konferenzen** (Chemnitzer Linux-Tage, Congress, GPN, Datenspuren …) – Schwerpunkt am Anfang des Jahres
2. **Breite Öffentlichkeit** (Kommune, Bibliothek, Presse, Nachbarschaft)
3. **Freifunk-intern** (Community-Treffen, WCW)

## Zusammenstellungen (geplant)

| Format | Dauer | Module |
|---|---|---|
| Lightning Talk | 5 min | 01 (kurz), 03 (kurz), 05 |
| Standard (Tech) | 20 min | 01, 02, 03, 04, 05, 99 |
| Standard (Öffentlichkeit) | 20 min | 01, 02, 06, 05, 99 |
| Ausführlich | 45 min | 01–08, 99 |

## Module

| # | Modul | Zielgruppe | Quellen | Stand |
|---|---|---|---|---|
| 01 | Vision und Werte | alle | fast alle Talks (`freifunk.md`), *Free networks for everyone* | **Entwurf fertig** (6 Folien, ca. 8 min) |
| 02 | Wie es funktioniert | alle | Szenarien aus *BeLUG*/*Mitmachkonferenz 2023*, *Free networks for everyone*, *Grundlagen* (re:publica 2016) | **Entwurf fertig** (6 Folien, ca. 7,5 min) |
| 03 | 25 Jahre Freifunk (Zeitleiste) | alle | *Einführung Weimarnetz* (2013/14), *BeLUG* (Geschichte), *Social Impact* | **Entwurf fertig** (9 Folien, ca. 13 min; Jahreszahlen teils noch zu prüfen) |
| 04 | Technik heute | Tech | – | **komplett neu**, alte Folien (OLSR, B.A.T.M.A.N., VPN wegen Störerhaftung) veraltet |
| 05 | Mitmachen | alle | *Grundlagen* (re:publica 2016), *Netzinterne Dienste* (2016) | **Entwurf fertig** (4 Folien, ca. 5 min) |
| 06 | Gesellschaft und Politik | Öffentlichkeit | *Überwachungsstaat* (CryptoCon15), *Social Impact* (Battlemesh v10), *Internet access is a human right* (2016) | Stoff reichlich, muss aktualisiert werden |
| 07 | Community und Infrastruktur | Tech, intern | *Vorstellung c-base/NUUG* (`community.md`), *Die Freifunk API* (GPN16), *API goes international*, *GSoC 2016* | Struktur übernehmbar, Zahlen veraltet |
| 08 | Reclaim your Internet | Öffentlichkeit | *Internet access is a human right* (2016) | an Kampagne anpassen |
| 99 | Eure Community (Vorlage) | alle | – | **Vorlage fertig**, Beispiel: `communities/weimarnetz` |

## Details pro Modul

### 01 Vision und Werte
- **Übernehmen:** Vision-Zitat; „frei“ = offen und öffentlich, anonym zugänglich, nicht kommerziell, unzensiert, im Besitz einer Gemeinschaft, dezentral organisiert; Ziele (digitale Spaltung verringern, alternative Infrastruktur, Wissen vermitteln). Die Sprechernotizen aus den alten Talks sind gut.
- **Stilvorbild:** Einstieg aus *Free networks for everyone*: „The internet in your pocket is usually rented“ → „What if the network belonged to the street?“
- **Offen:** Pico Peering Agreement und Memorandum of Understanding erwähnen?

### 02 Wie es funktioniert
- **Übernehmen:** Szenarien Fensterbrett, Balkon/Dach, Kirchturm/Backbone (Bilder `participate_*`), Bild „Eimerkette“ statt Rechenzentrum.
- **Neu:** Nutzung aus Sicht der Nutzenden (offenes WLAN, keine Registrierung), eigene Dienste im Netz.
- **Offen:** Lizenz der Szenario-Grafiken klären.

### 03 25 Jahre Freifunk
- **Vorhandene Fakten:** OPAL-Netz in Ostdeutschland → Bedarf an günstigem Breitband; Linksys WRT54G, GPL-Durchsetzung → OpenWrt; erste Schritte 2000/2001; freifunk.net seit 2003; erster Höhepunkt 2006–2008; starkes Wachstum ab 2012; Geflüchtetenhilfe ab 2012 / 2015 (freifunk-hilft.de); Fall der Störerhaftung 2017.
- **Neu:** echte Zeitleiste bis 2027, mit Bildern aus den Communities. Abstimmen mit der AG Timeline/Chronik.
- **Offen:** Welches Ereignis gilt als „Geburtsstunde“ 2002?

### 04 Technik heute
- **Komplett neu**, geschrieben von Leuten, die den aktuellen Stand in ihren Communities betreiben: Firmware (Gluon, OpenWrt), Routing (Layer 2 / Layer 3, aktuelle Protokolle), Backbone und Richtfunk, Uplinks.
- **Offen:** Wer schreibt das? Gibt es Unterschiede zwischen Communities, die wir zeigen wollen?

### 05 Mitmachen
- **Übernehmen:** Netz nutzen, Router aufstellen, Dienste anbieten, Idee verbreiten.
- **Aktualisieren:** Links (community.freifunk.net, Kontaktformular), Mastodon statt Twitter/Jabber, gemeinsamer Hashtag.
- **Offen:** Was ist heute ein empfehlenswerter Einsteiger-Router?

### 06 Gesellschaft und Politik
- **Übernehmen:** Menschenrecht auf Zugang (UN, Europarat, BGH 2013), Freifunk nach Snowden, soziale Projekte (Geflüchtete, Jugendzentren, Festivals), Fallstricke bei Förderung („nur mit Captive Portal“, „nur mit Jugendschutzfilter“).
- **Aktualisieren:** Störerhaftung als Erfolgsgeschichte statt als aktuelles Problem; TMG → DDG; aktuelle Themen (Funkanlagen-Richtlinie/Routerfreiheit, Gemeinnützigkeit, Vorratsdatenspeicherung, Katastrophenschutz).
- **Offen:** Mit Monic klären, ob ihre Folien von 2016 weiterverwendet werden dürfen.

### 07 Community und Infrastruktur
- **Übernehmen:** Communities sind unabhängig, kein Top-down; gemeinsame Ressourcen (Förderverein freie Netzwerke, Freifunk Rheinland …); Treffen (WCW, Congress, Camp); Freifunk API (Karte, Feeds, Kalender).
- **Aktualisieren:** Zahlen aus der API holen statt „436 Communities / 47.000 Knoten“; prüfen, welche Dienste noch laufen.

### 08 Reclaim your Internet
- Abstimmen mit der Kampagnenwebsite „Reclaim your Internet“.
- Grundlage: *Internet access is a human right* (2016), *Überwachungsstaat* („Netze und Dienste in unsere Hände!“).

### 99 Eure Community (Vorlage)
- Platzhalter: Name, Logo, Karte, Zahl der Knoten, Fotos, Treffpunkte, Kontakt.

## Lizenzen und Bilder

- Andis Talk-Repo `andibraeu/talks` steht unter CC0, das ist unproblematisch.
- Im Talk *Grundlagen* (re:publica 2016) sind Fotos unter **CC BY-NC** – nicht mit CC BY-SA vereinbar, müssen ersetzt oder neu angefragt werden.
- Bei jedem übernommenen Bild Quelle und Lizenz in `QUELLEN.md` des Moduls eintragen.

## Offene Fragen

- Gibt es ein Corporate Design für das Jubiläum (Logo, Farben, Schrift)?
- Wer pflegt das Repo (2–3 Maintainer)?
- Deutsch und Englisch parallel? Mehrere Talks liegen bereits auf Englisch vor.
