#!/usr/bin/env python3
"""Erzeugt die Layout-Vorlagen unter template/<name>/reference.pptx.

Die Vorlagen basieren auf der Standardvorlage von Pandoc und werden hier nur
eingefärbt und um Gestaltungselemente ergänzt. Wer ein Layout lieber in
LibreOffice Impress gestaltet, kann die erzeugte Datei öffnen, anpassen und
als PPTX unter demselben Namen speichern – dann dieses Skript für dieses
Layout aber nicht mehr laufen lassen.

Aufruf:   scripts/make_templates.py            # alle Layouts
          scripts/make_templates.py freifunk   # nur eines
Benötigt: pandoc, Python 3 mit python-pptx
"""
import copy
import subprocess
import sys
import tempfile
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Pt

ROOT = Path(__file__).resolve().parent.parent
NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
}

# Farben aus dem offiziellen Logo (template/logos/freifunk-logo.svg)
MAGENTA = "DE2C68"
GELB = "FFCC33"
DUNKEL = "333333"
GRAU = "666666"
WEISS = "FFFFFF"

# Platzhalter, den scripts/vortrag.py durch den Community-Namen ersetzt
COMMUNITY_PLATZHALTER = "{{COMMUNITY}}"

LAYOUTS = {
    "einfach": {
        "logo": False,
        "beschreibung": "Schlicht, schwarz auf weiß, zum Selbstanpassen in Impress",
        "schrift": "Open Sans",
        "titelfarbe": DUNKEL,
        "akzent": GRAU,
        "titelfolie_hintergrund": None,
        "balken": None,
        "fusszeile": None,
    },
    "freifunk": {
        "logo": True,
        "beschreibung": "Freifunk-Farben Magenta und Gelb",
        "schrift": "Open Sans",
        "titelfarbe": MAGENTA,
        "akzent": MAGENTA,
        "titelfolie_hintergrund": MAGENTA,
        "balken": MAGENTA,
        "fusszeile": "freifunk.net",
    },
    "jubilaeum": {
        "logo": True,
        "beschreibung": "Platzhalter für das 25-Jahre-Design, bis es fertig ist",
        "schrift": "Open Sans",
        "titelfarbe": DUNKEL,
        "akzent": MAGENTA,
        "titelfolie_hintergrund": DUNKEL,
        "balken": GELB,
        "fusszeile": "25 Jahre Freifunk · 2002–2027",
    },
    "community": {
        "logo": True,
        "beschreibung": "Freifunk-Farben mit dem Namen der eigenen Community in der Fußzeile",
        "schrift": "Open Sans",
        "titelfarbe": MAGENTA,
        "akzent": MAGENTA,
        "titelfolie_hintergrund": MAGENTA,
        "balken": MAGENTA,
        "fusszeile": COMMUNITY_PLATZHALTER + " · freifunk.net",
    },
}


def pandoc_vorlage(ziel):
    subprocess.run(
        ["pandoc", "-o", str(ziel), "--print-default-data-file", "reference.pptx"], check=True
    )


def setze_theme(prs, cfg):
    """Farben und Schriften im Theme der Masterfolie setzen."""
    master = prs.slide_master
    theme_part = next(
        r.target_part for r in master.part.rels.values() if r.reltype.endswith("/theme")
    )
    theme = etree.fromstring(theme_part.blob)
    schema = theme.find(".//a:clrScheme", NS)
    farben = {
        "dk2": DUNKEL, "lt2": "F2F2F2",
        "accent1": cfg["akzent"], "accent2": GELB, "accent3": DUNKEL,
        "accent4": GRAU, "accent5": MAGENTA, "accent6": GELB,
        "hlink": cfg["akzent"], "folHlink": GRAU,
    }
    for name, wert in farben.items():
        el = schema.find(f"a:{name}", NS)
        for kind in list(el):
            el.remove(kind)
        etree.SubElement(el, f"{{{NS['a']}}}srgbClr", val=wert)
    for font in theme.findall(".//a:fontScheme/*/a:latin", NS):
        font.set("typeface", cfg["schrift"])
    theme_part._blob = etree.tostring(theme, xml_declaration=True, encoding="UTF-8", standalone=True)


def farbe_im_stil(stil, farbe, fett=False):
    """Erste Ebene eines Textstils (titleStyle/bodyStyle) einfärben."""
    lvl = stil.find("a:lvl1pPr", NS)
    defrpr = lvl.find("a:defRPr", NS)
    for alt in defrpr.findall("a:solidFill", NS):
        defrpr.remove(alt)
    fill = etree.Element(f"{{{NS['a']}}}solidFill")
    etree.SubElement(fill, f"{{{NS['a']}}}srgbClr", val=farbe)
    defrpr.insert(0, fill)
    if fett:
        defrpr.set("b", "1")


def setze_textstile(prs, cfg):
    master = prs.slide_master._element
    farbe_im_stil(master.find(".//p:txStyles/p:titleStyle", NS), cfg["titelfarbe"], fett=True)
    farbe_im_stil(master.find(".//p:txStyles/p:bodyStyle", NS), DUNKEL)


def nach_hinten(el):
    """Form ganz nach hinten legen (direkt nach den Gruppeneigenschaften)."""
    tree = el.getparent()
    tree.remove(el)
    tree.insert(2, el)


class Uebertrag:
    """python-pptx kann auf Master und Layouts keine Formen anlegen. Deshalb werden
    sie auf einer Hilfsfolie gebaut und ihr XML in Master oder Layout kopiert."""

    def __init__(self, basis):
        self.prs = Presentation(basis)
        self.folie = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.naechste_id = 1000

    def einfuegen(self, shape, ziel_shapes):
        el = copy.deepcopy(shape._element)
        shape._element.getparent().remove(shape._element)
        el.find(".//p:cNvPr", NS).set("id", str(self.naechste_id))
        self.naechste_id += 1
        ziel_shapes._spTree.append(el)
        return el


UEBERTRAG = None
LOGO_DIR = ROOT / "template" / "logos"


def bild(ziel, pfad, x, y, b=None, h=None):
    """Bild in Master oder Layout `ziel` einsetzen (Seitenverhältnis bleibt erhalten)."""
    pic = UEBERTRAG.folie.shapes.add_picture(str(pfad), x, y, b, h)
    el = copy.deepcopy(pic._element)
    pic._element.getparent().remove(pic._element)
    _, rid = ziel.part.get_or_add_image_part(str(pfad))
    el.find(f".//{{{NS['a']}}}blip").set(
        "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed", rid)
    el.find(".//p:cNvPr", NS).set("id", str(UEBERTRAG.naechste_id))
    UEBERTRAG.naechste_id += 1
    ziel.shapes._spTree.append(el)
    return el


def platte(ziel_shapes, x, y, b, h):
    s = UEBERTRAG.folie.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, b, h)
    s.fill.solid()
    s.fill.fore_color.rgb = RGBColor.from_string(WEISS)
    s.line.fill.background()
    s.shadow.inherit = False
    s.adjustments[0] = 0.12
    return UEBERTRAG.einfuegen(s, ziel_shapes)


def rechteck(ziel_shapes, x, y, b, h, farbe):
    s = UEBERTRAG.folie.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, b, h)
    s.fill.solid()
    s.fill.fore_color.rgb = RGBColor.from_string(farbe)
    s.line.fill.background()
    s.shadow.inherit = False
    return UEBERTRAG.einfuegen(s, ziel_shapes)


def textfeld(ziel_shapes, x, y, b, h, text, farbe, groesse=12, rechts=True):
    tb = UEBERTRAG.folie.shapes.add_textbox(x, y, b, h)
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT if rechts else PP_ALIGN.LEFT
    r = p.add_run()
    r.text = text
    r.font.size = Pt(groesse)
    r.font.color.rgb = RGBColor.from_string(farbe)
    return UEBERTRAG.einfuegen(tb, ziel_shapes)


def placeholder_farbe(placeholder, farbe, links=False):
    """Textfarbe (und optional linksbündig) eines Layout-Platzhalters über dessen lstStyle setzen."""
    txbody = placeholder._element.find(".//p:txBody", NS)
    lst = txbody.find("a:lstStyle", NS)
    if lst is None:
        lst = etree.SubElement(txbody, f"{{{NS['a']}}}lstStyle")
        txbody.remove(lst)
        txbody.insert(1, lst)
    for kind in list(lst):
        lst.remove(kind)
    lvl = etree.SubElement(lst, f"{{{NS['a']}}}lvl1pPr")
    if links:
        lvl.set("algn", "l")
    rpr = etree.SubElement(lvl, f"{{{NS['a']}}}defRPr")
    fill = etree.SubElement(rpr, f"{{{NS['a']}}}solidFill")
    etree.SubElement(fill, f"{{{NS['a']}}}srgbClr", val=farbe)


def platz_fuer_fusszeile(prs):
    """Textbereiche so kürzen, dass sie nicht in die Fußzeile laufen."""
    grenze = int(prs.slide_height * 0.9)
    for layout in [prs.slide_master, *prs.slide_layouts]:
        for ph in layout.placeholders:
            if ph.placeholder_format.type in (1, 3):  # Titel, zentrierter Titel
                continue
            if ph.top is not None and ph.height is not None and ph.top + ph.height > grenze:
                if ph.top < grenze:
                    ph.height = Emu(grenze - ph.top)


def gestalte(prs, cfg):
    w, h = prs.slide_width, prs.slide_height
    master = prs.slide_master
    if cfg["fusszeile"]:
        platz_fuer_fusszeile(prs)

    if cfg["balken"]:
        # schmaler Farbbalken am oberen Rand jeder Folie
        nach_hinten(rechteck(master.shapes, 0, 0, w, Emu(int(h * 0.025)), cfg["balken"]))
    fuss_breite = 0.56 if cfg["logo"] else 0.6
    if cfg["fusszeile"]:
        textfeld(master.shapes, Emu(int(w * 0.35)), Emu(int(h * 0.925)), Emu(int(w * fuss_breite)),
                 Emu(int(h * 0.06)), cfg["fusszeile"], GRAU, groesse=11)
    if cfg["logo"]:
        # Freifunk-Signet klein unten rechts auf jeder Folie
        hoehe = int(h * 0.06)
        signet = LOGO_DIR / "freifunk-signet.png"
        sb, sh = Image.open(signet).size
        breite = int(hoehe * sb / sh)
        bild(master, signet, Emu(int(w * 0.97) - breite), Emu(int(h * 0.925)), Emu(breite), Emu(hoehe))

    titel_layout = prs.slide_layouts[0]
    if cfg["titelfolie_hintergrund"]:
        nach_hinten(rechteck(titel_layout.shapes, 0, 0, w, h, cfg["titelfolie_hintergrund"]))
        titel = next(ph for ph in titel_layout.placeholders if ph.placeholder_format.type == 3)
        untertitel = next(ph for ph in titel_layout.placeholders if ph.placeholder_format.type == 4)
        untertitel.left, untertitel.width = titel.left, titel.width
        akzent = GELB if cfg["titelfolie_hintergrund"] != GELB else WEISS
        rechteck(titel_layout.shapes, titel.left + Emu(91440), Emu(int(h * 0.53)),
                 Emu(int(w * 0.12)), Emu(int(h * 0.012)), akzent)
        for ph in titel_layout.placeholders:
            placeholder_farbe(ph, WEISS, links=True)
        if cfg["fusszeile"]:
            textfeld(titel_layout.shapes, Emu(int(w * 0.35)), Emu(int(h * 0.925)),
                     Emu(int(w * 0.6)), Emu(int(h * 0.06)), cfg["fusszeile"], WEISS, groesse=11)
        if cfg["logo"]:
            # Freifunk-Logo (Schriftzug neben dem Signet) oben links auf weißer Fläche
            logo = LOGO_DIR / "freifunk-logo-quer.png"
            lb, lh = Image.open(logo).size
            hoehe = int(h * 0.11)
            breite = int(hoehe * lb / lh)
            rand = int(hoehe * 0.2)
            x, y = int(titel.left) + 91440, int(h * 0.07)
            platte(titel_layout.shapes, Emu(x - rand), Emu(y - rand), Emu(breite + 2 * rand), Emu(hoehe + 2 * rand))
            bild(titel_layout, logo, Emu(x), Emu(y), Emu(breite), Emu(hoehe))


def baue(name):
    cfg = LAYOUTS[name]
    ziel = ROOT / "template" / name / "reference.pptx"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        basis = Path(tmp) / "basis.pptx"
        pandoc_vorlage(basis)
        prs = Presentation(basis)
        global UEBERTRAG
        UEBERTRAG = Uebertrag(basis)
    setze_theme(prs, cfg)
    setze_textstile(prs, cfg)
    gestalte(prs, cfg)
    prs.save(ziel)
    print(f"{name:<10} {cfg['beschreibung']} → {ziel.relative_to(ROOT)}")


def main():
    namen = sys.argv[1:] or list(LAYOUTS)
    for n in namen:
        if n not in LAYOUTS:
            sys.exit(f"Unbekanntes Layout '{n}'. Verfügbar: {', '.join(LAYOUTS)}")
        baue(n)


if __name__ == "__main__":
    main()
