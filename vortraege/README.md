# Vorträge zusammenstellen

Jede `.yaml`-Datei in diesem Ordner beschreibt einen Vortrag: welche Module in welcher Reihenfolge, in Lang- oder Kurzfassung, mit welchem Titel. Daraus entsteht eine fertige ODP und PDF mit Titel- und Schlussfolie.

## Eigenen Vortrag anlegen

1. Eine Beispieldatei kopieren, z. B. `beispiel-20min.yaml` → `clt-2027.yaml` (weiteres Beispiel: `beispiel-kurz.yaml`)
2. Titel, Namen und Module anpassen
3. Bauen:

```sh
scripts/vortrag.py vortraege/clt-2027.yaml          # ODP + PDF nach build/
scripts/vortrag.py vortraege/clt-2027.yaml --zeit   # nur Sprechzeit anzeigen
```

`scripts/build.sh` baut alle Module und alle Vorträge auf einmal.

## Ohne Git: Vortrag per Issue bestellen

Unter **Issues → New issue → Vortrag bestellen** gibt es ein Formular mit Titel, Namen, Fassung und Häkchen für die Module. Nach dem Absenden baut GitHub Actions den Vortrag und antwortet nach ein paar Minuten mit Links zu ODP und PDF. Wird das Issue bearbeitet, wird der Vortrag neu gebaut.

Die Module erscheinen dabei in der Reihenfolge der Liste. Für eine eigene Reihenfolge eine Vortragsdatei anlegen.

## Fertige Folien herunterladen

Bei jeder Änderung auf `main` werden alle Module und Beispielvorträge neu gebaut und unter dem Release **„Aktuelle Folien“** bereitgestellt.

## Felder

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `titel` | ja | Titel auf der Titelfolie |
| `untertitel` | nein | z. B. Name der Konferenz |
| `vortragende` | nein | Namen und Community |
| `datum` | nein | Datum auf der Titelfolie |
| `fassung` | nein | `lang` (Standard, alle Folien) oder `kurz` (nur Folien mit `{.kurz}`) |
| `layout` | nein | `freifunk` (Standard), `einfach`, `jubilaeum` oder `community`, siehe [template/](../template/) |
| `community` | nein | Name der Community für die Fußzeile im Layout `community` |
| `logo` | nein | Community-Logo: https-Link oder Pfad im Repository (PNG/JPEG, siehe unten) |
| `module` | ja | Liste der Modulordner aus `module/`, in Vortragsreihenfolge |
| `kontakt` | nein | Text auf der Schlussfolie |
| `sprache` | nein | Sprachcode, Standard `de` |

## Sprechzeit

Das Skript liest die Zeitangaben aus den Sprechernotizen („Ca. 90 Sekunden“, „Ca. 2 Minuten“) und zählt sie pro Modul und insgesamt zusammen. Folien ohne Zeitangabe werden aufgelistet.

## Kurzfassung

In den Modulen werden Folien, die auch in einen kurzen Vortrag gehören, so markiert:

```markdown
## Freifunk in einem Satz {.kurz}
```

Mit `fassung: kurz` werden nur diese Folien übernommen.

## Logo

Mit `logo` (bzw. dem Feld „Logo (Link)“ im Bestellformular) kommt ein Community-Logo in den Vortrag: groß oben rechts auf der Titelfolie (bei farbigen Layouts auf einer weißen Fläche) und klein links in der Fußzeile jeder Folie. Es funktioniert in allen Layouts.

Das Logo wird ohne Verzerrung in einen Rahmen mit Seitenverhältnis **3:1** (Breite : Höhe) eingepasst. Transparente Ränder werden abgeschnitten.

- Format: **PNG** (am besten mit transparentem Hintergrund) oder JPEG. SVG geht nicht.
- Größe: mindestens 600 px breit, höchstens 5 MB
- Seitenverhältnis: zwischen 1:1 (quadratisch) und 3:1. Breitere Logos werden entsprechend flacher.
- Link: muss mit `https://` beginnen und direkt auf die Bilddatei zeigen (bei GitHub den „Raw“-Link nehmen)
