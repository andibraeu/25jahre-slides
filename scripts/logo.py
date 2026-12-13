"""Community-Logo laden, prüfen und in eine Layout-Vorlage einsetzen.

Das Logo kommt als https-Link oder als Pfad im Repository. Es wird als PNG
normalisiert und ohne Verzerrung in zwei feste Rahmen eingepasst:

- Titelfolie: oben rechts, Rahmen im Seitenverhältnis 3:1
- alle anderen Folien: unten links in der Fußzeile, gleiches Seitenverhältnis

Empfehlung für Logos: PNG mit transparentem Hintergrund, mindestens 600 px
breit, Seitenverhältnis zwischen 1:1 und 3:1 (breiter als 3:1 wird kleiner).
"""
import copy
import io
import urllib.request
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Emu

ROOT = Path(__file__).resolve().parent.parent
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"

MAX_BYTES = 5 * 1024 * 1024
MAX_PIXEL = 4000
SEITENVERHAELTNIS = 3.0  # Breite : Höhe der Logo-Rahmen

# Rahmen als Anteil der Folienbreite/-höhe: (links, oben, breite, höhe)
RAHMEN_TITEL = (0.70, 0.07, 0.24, None)    # Höhe ergibt sich aus dem Seitenverhältnis
RAHMEN_FUSS = (0.03, 0.925, 0.12, None)


class LogoFehler(Exception):
    pass


def lade_logo(quelle):
    """Liefert das Logo als PNG-Bytes. quelle: https-URL oder Pfad im Repository."""
    if quelle.startswith("https://"):
        req = urllib.request.Request(quelle, headers={"User-Agent": "25jahre-slides"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                daten = resp.read(MAX_BYTES + 1)
        except Exception as e:  # noqa: BLE001 – Meldung für Menschen
            raise LogoFehler(f"Das Logo konnte nicht geladen werden ({e}).") from e
    elif "://" in quelle:
        raise LogoFehler("Logo-Links müssen mit https:// beginnen.")
    else:
        pfad = (ROOT / quelle).resolve()
        if ROOT not in pfad.parents or not pfad.is_file():
            raise LogoFehler(f"Die Logo-Datei '{quelle}' gibt es im Repository nicht.")
        daten = pfad.read_bytes()[: MAX_BYTES + 1]

    if len(daten) > MAX_BYTES:
        raise LogoFehler("Das Logo ist größer als 5 MB.")
    try:
        bild = Image.open(io.BytesIO(daten))
        bild.load()
    except Exception as e:  # noqa: BLE001
        raise LogoFehler(
            "Die Datei ist kein lesbares Bild. Bitte PNG oder JPEG verwenden (SVG geht nicht)."
        ) from e
    if bild.format not in ("PNG", "JPEG", "WEBP", "GIF"):
        raise LogoFehler(f"Bildformat {bild.format} wird nicht unterstützt, bitte PNG oder JPEG.")
    if max(bild.size) > MAX_PIXEL:
        bild.thumbnail((MAX_PIXEL, MAX_PIXEL))
    bild = bild.convert("RGBA")
    # Transparente Ränder abschneiden, damit das Logo den Rahmen gut ausnutzt
    box = bild.getbbox()
    if box:
        bild = bild.crop(box)
    out = io.BytesIO()
    bild.save(out, "PNG")
    return out.getvalue(), bild.size


def _einpassen(rahmen, bildgroesse, folie_b, folie_h, rechtsbuendig):
    links, oben, breite, _ = rahmen
    rb = folie_b * breite
    rh = rb / SEITENVERHAELTNIS
    bb, bh = bildgroesse
    faktor = min(rb / bb, rh / bh)
    b, h = bb * faktor, bh * faktor
    x = folie_b * links + (rb - b if rechtsbuendig else 0)
    y = folie_h * oben + (rh - h) / 2
    return Emu(int(x)), Emu(int(y)), Emu(int(b)), Emu(int(h))


def _bild_in(ziel, hilfsfolie, png, rahmen, groesse, folie_b, folie_h, rechtsbuendig, naechste_id):
    """Bild auf der Hilfsfolie anlegen und in Master/Layout `ziel` verschieben."""
    x, y, b, h = _einpassen(rahmen, groesse, folie_b, folie_h, rechtsbuendig)
    pic = hilfsfolie.shapes.add_picture(io.BytesIO(png), x, y, b, h)
    el = copy.deepcopy(pic._element)
    pic._element.getparent().remove(pic._element)
    _, rid = ziel.part.get_or_add_image_part(io.BytesIO(png))
    el.find(f".//{{{NS_A}}}blip").set(f"{{{NS_R}}}embed", rid)
    el.find(f".//{{{NS_P}}}cNvPr").set("id", str(naechste_id))
    ziel.shapes._spTree.append(el)


def _platte(ziel, hilfsfolie, rahmen, folie_b, folie_h, naechste_id):
    """Weiße Fläche hinter dem Titel-Logo, damit es auf farbigem Grund lesbar bleibt."""
    links, oben, breite, _ = rahmen
    rb = folie_b * breite
    rh = rb / SEITENVERHAELTNIS
    rand = rh * 0.15
    s = hilfsfolie.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Emu(int(folie_b * links - rand)), Emu(int(folie_h * oben - rand)),
        Emu(int(rb + 2 * rand)), Emu(int(rh + 2 * rand)),
    )
    s.fill.solid()
    s.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    s.line.fill.background()
    s.shadow.inherit = False
    s.adjustments[0] = 0.12
    el = copy.deepcopy(s._element)
    s._element.getparent().remove(s._element)
    el.find(f".//{{{NS_P}}}cNvPr").set("id", str(naechste_id))
    ziel.shapes._spTree.append(el)


def setze_logo(pptx_pfad, png, groesse, platte=False):
    """Logo in Titelfolien-Layout (oben rechts) und Master (Fußzeile links) einsetzen.

    platte=True legt auf der Titelfolie eine weiße Fläche hinter das Logo
    (für Layouts mit farbiger Titelfolie)."""
    prs = Presentation(pptx_pfad)
    b, h = prs.slide_width, prs.slide_height
    hilf = prs.slides.add_slide(prs.slide_layouts[6])
    if platte:
        _platte(prs.slide_layouts[0], hilf, RAHMEN_TITEL, b, h, 1999)
    _bild_in(prs.slide_layouts[0], hilf, png, RAHMEN_TITEL, groesse, b, h, True, 2000)
    _bild_in(prs.slide_master, hilf, png, RAHMEN_FUSS, groesse, b, h, False, 2001)
    # Auf der Titelfolie nur das große Logo zeigen, nicht zusätzlich das aus der Fußzeile
    prs.slide_layouts[0]._element.set("showMasterSp", "0")
    # Hilfsfolie wieder entfernen
    sld_ids = prs.slides._sldIdLst
    for sld_id in list(sld_ids):
        if prs.part.related_part(sld_id.rId) is hilf.part:
            prs.part.drop_rel(sld_id.rId)
            sld_ids.remove(sld_id)
    prs.save(pptx_pfad)
