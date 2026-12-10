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

## Felder

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `titel` | ja | Titel auf der Titelfolie |
| `untertitel` | nein | z. B. Name der Konferenz |
| `vortragende` | nein | Namen und Community |
| `datum` | nein | Datum auf der Titelfolie |
| `fassung` | nein | `lang` (Standard, alle Folien) oder `kurz` (nur Folien mit `{.kurz}`) |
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
