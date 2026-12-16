#!/usr/bin/env python3
"""Wandelt den Text eines "Vortrag bestellen"-Issues in eine Vortragsdatei um.

Aufruf:
    scripts/issue_zu_vortrag.py ziel.yaml < issue-text.md

Der Issue-Text kommt aus dem Formular .github/ISSUE_TEMPLATE/vortrag-bestellen.yml.
Bei ungültigen Eingaben endet das Skript mit Code 2 und schreibt eine
verständliche Meldung nach stderr.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FELDER = {
    "Titel": "titel",
    "Untertitel": "untertitel",
    "Vortragende": "vortragende",
    "Datum": "datum",
    "Fassung": "fassung",
    "Layout": "layout",
    "Community": "community",
    "Logo (Link)": "logo",
    "Kontakt auf der Schlussfolie": "kontakt",
}


def abschnitte(text):
    teile = re.split(r"^### +(.+?)\s*$", text.replace("\r\n", "\n"), flags=re.M)
    return {teile[i].strip(): teile[i + 1].strip() for i in range(1, len(teile) - 1, 2)}


def fehler(meldung):
    print(meldung, file=sys.stderr)
    sys.exit(2)


def main():
    if len(sys.argv) != 2:
        fehler("Aufruf: issue_zu_vortrag.py ziel.yaml < issue-text.md")
    a = abschnitte(sys.stdin.read())

    vortrag = {}
    for label, feld in FELDER.items():
        wert = a.get(label, "")
        if wert and wert != "_No response_":
            vortrag[feld] = " ".join(wert.split())[:200]

    vorhanden = {p.name for p in (ROOT / "module").iterdir() if p.is_dir()}
    module = []
    for zeile in a.get("Module", "").splitlines():
        m = re.match(r"-\s*\[[xX]\]\s*(\S+)", zeile.strip())
        if m and m.group(1) in vorhanden and m.group(1) not in module:
            module.append(m.group(1))
    cm = a.get("Community-Modul", "").strip()
    if cm and cm != "_No response_":
        communities = {p.name for p in (ROOT / "communities").iterdir() if p.is_dir()}
        if cm not in communities:
            fehler(f"Das Community-Modul '{cm[:50]}' gibt es nicht. Vorhanden: {', '.join(sorted(communities))}")
        if "99-eure-community" in module:
            module[module.index("99-eure-community")] = cm
        else:
            module.append(cm)
    if not module:
        fehler("Es wurde kein Modul ausgewählt.")
    vortrag["module"] = module

    if not vortrag.get("titel"):
        fehler("Der Titel fehlt.")
    if vortrag.get("fassung") not in ("lang", "kurz"):
        vortrag["fassung"] = "lang"
    if vortrag.get("logo") and not vortrag["logo"].startswith("https://"):
        fehler("Der Logo-Link muss mit https:// beginnen.")
    layouts = {p.name for p in (ROOT / "template").iterdir() if p.is_dir()}
    if vortrag.get("layout") not in layouts:
        vortrag["layout"] = "freifunk"

    Path(sys.argv[1]).write_text(
        yaml.safe_dump(vortrag, allow_unicode=True, sort_keys=False), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
