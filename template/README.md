# Layouts

Jedes Layout ist eine Vorlage `template/<name>/reference.pptx`, die Pandoc als Design übernimmt (Farben, Schriften, Masterfolie). Daraus entstehen ODP und PDF.

| Layout | Gedacht für |
|---|---|
| `einfach` | Schlicht, schwarz auf weiß. Für alle, die die ODP danach in Impress selbst gestalten wollen |
| `freifunk` | Freifunk-Farben (Magenta `#DC0067`, Gelb `#FFB400`), Titelfolie in Magenta, `freifunk.net` in der Fußzeile. **Standard** |
| `jubilaeum` | Vorläufiger Platzhalter für das 25-Jahre-Design: dunkle Titelfolie, gelber Balken, „25 Jahre Freifunk · 2002–2027“ in der Fußzeile |
| `community` | Wie `freifunk`, aber mit dem Namen der eigenen Community in der Fußzeile (Feld `community` in der Vortragsdatei bzw. im Bestellformular) |

Schrift ist überall **Open Sans**. Ist sie nicht installiert, nimmt LibreOffice eine Ersatzschrift.

## Layouts ändern

Die Vorlagen werden von `scripts/make_templates.py` erzeugt (benötigt `python-pptx`). Farben, Fußzeilen und Schrift stehen oben im Skript in `LAYOUTS`. Nach einer Änderung:

```sh
scripts/make_templates.py            # alle Layouts neu erzeugen
scripts/make_templates.py jubilaeum  # nur eines
```

## Ein Layout in Impress gestalten

Sobald es z. B. das 25-Jahre-Design gibt, kann man ein Layout auch von Hand gestalten:

1. `template/<name>/reference.pptx` in LibreOffice Impress öffnen
2. Unter *Ansicht → Masterfolie* Farben, Schriften, Logo und Hintergründe anpassen. Die Platzhalter (Titel, Inhalt) bitte nicht löschen, nur verschieben und formatieren
3. Als **PowerPoint (.pptx)** unter demselben Namen speichern
4. Den Eintrag für dieses Layout aus `LAYOUTS` in `scripts/make_templates.py` entfernen, damit er nicht überschrieben wird

Im Layout `community` steht in der Fußzeile der Platzhalter `{{COMMUNITY}}`. Er wird beim Bauen durch den Community-Namen ersetzt und muss erhalten bleiben.

## Logos

Die Vorlagen enthalten kein festes Logo. Ein Community-Logo kann pro Vortrag per Link übergeben werden und wird beim Bauen in Titelfolie und Fußzeile eingesetzt (`scripts/logo.py`). Vorgaben zu Format und Seitenverhältnis: [vortraege/README.md](../vortraege/README.md#logo).
