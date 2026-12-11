# 25 Jahre Freifunk – gemeinsames Slidedeck

2027 wird Freifunk 25 Jahre alt. Dieses Repository sammelt einen **Folien-Baukasten**, aus dem sich alle bedienen können, die im Jubiläumsjahr einen Vortrag über Freifunk halten wollen – auf Tech-Konferenzen, beim Community-Treffen, in der Bibliothek oder im Stadtrat.

> **Status:** Aufbauphase. Noch gibt es keine fertigen Folien, sondern Gliederungen und eine [Inhaltsübersicht](INHALTE.md). Mach mit!

## Idee

- **Module statt eines großen Decks.** Jedes Modul behandelt ein Thema und funktioniert für sich. Ein Vortrag ist eine Auswahl von Modulen.
- **Fertige Zusammenstellungen** für 5 Minuten (Lightning Talk), 20 Minuten und 45 Minuten.
- **Sprechernotizen auf jeder Folie**, mit grober Zeitangabe, damit auch Leute vortragen können, die die Folien nicht selbst geschrieben haben.
- **Erzählen statt Stichpunktlisten.** Als Stilvorbild dient der Talk *Freifunk – Free networks for everyone* (siehe [INHALTE.md](INHALTE.md)).
- **Eine Platzhalter-Vorlage „Eure Community“**, damit jede Community ihre eigene Karte, Zahlen und Fotos einbauen kann.

## Geplantes Werkzeug

Folien werden als **Markdown** geschrieben, ein Modul pro Ordner unter [`module/`](module/).
Daraus entstehen automatisch **ODP** (LibreOffice Impress) und **PDF**, mit editierbarem Text und Sprechernotizen. Technisch erzeugt [Pandoc](https://pandoc.org/) dafür zuerst eine PPTX als Zwischenschritt (Pandoc kann ODP nicht direkt schreiben), die LibreOffice dann umwandelt. Das Design kommt aus einer von mehreren **Layout-Vorlagen** in [`template/`](template/), die sich pro Vortrag auswählen lassen.

Lokal bauen (benötigt `pandoc` und LibreOffice):

```sh
scripts/build.sh                      # alle Module nach build/
scripts/build.sh 01-vision-und-werte  # nur ein Modul
```

- Wer Git kann, schreibt Markdown und schickt einen Pull Request.
- Wer lieber klickt, lädt die fertige ODP herunter und passt sie lokal an.
- Wer weder noch möchte, schreibt ein Issue mit Korrekturen, Ideen oder Feedback.

Sprechernotizen werden in Pandoc so geschrieben:

```markdown
## Folientitel

- Punkt 1
- Punkt 2

::: notes
Ca. 60 Sekunden. Was hier erzählt werden soll …
:::
```

Bei jeder Änderung baut GitHub Actions alle Module und Vorträge und legt sie im Release „Aktuelle Folien“ ab.

## Struktur

```
module/
  01-vision-und-werte/
  02-wie-es-funktioniert/
  03-25-jahre-freifunk/
  04-technik-heute/
  05-mitmachen/
  06-gesellschaft-und-politik/
  07-community-und-infrastruktur/
  08-reclaim-your-internet/
  99-eure-community/        # Platzhalter-Vorlage
vortraege/                  # Vortragsdateien: welche Module, lang oder kurz
template/                   # Layouts: einfach, freifunk, jubilaeum, community
scripts/                    # build.sh (alles bauen), vortrag.py (einen Vortrag bauen), make_templates.py (Layouts erzeugen)
INHALTE.md                  # Übersicht: Quellen, Stand, offene Fragen
```

## Eigenen Vortrag zusammenstellen

Eine Vortragsdatei in [`vortraege/`](vortraege/) legt fest, welche Module in welcher Reihenfolge vorkommen und ob die Lang- oder Kurzfassung genommen wird. Daraus baut `scripts/vortrag.py` eine fertige ODP und PDF mit Titel- und Schlussfolie und zeigt die geschätzte Sprechzeit an. Details: [vortraege/README.md](vortraege/README.md).

```sh
scripts/vortrag.py vortraege/beispiel-20min.yaml
```

## Mitmachen

1. Such dir in den [Issues](../../issues) ein Modul aus und schreib kurz, dass du dran bist.
2. Schreib die Folien in die `folien.md` des Moduls, mit Sprechernotizen.
3. Bilder kommen nach `module/<modul>/media/` und werden in `module/<modul>/QUELLEN.md` mit Urheber·in und Lizenz eingetragen.
4. Pull Request stellen.

**Bilder:** Bitte nur Bilder mit einer Lizenz, die mit CC BY-SA 4.0 vereinbar ist (CC0, CC BY, CC BY-SA). **Keine** NC- oder ND-Lizenzen.

## Lizenz

Inhalte stehen unter [CC BY-SA 4.0](LICENSE.md), sofern bei einzelnen Dateien nichts anderes angegeben ist.
