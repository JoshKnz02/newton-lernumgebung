#!/usr/bin/env python3
"""Erzeugt aus Begleitheft.html beide PDF-Dateien und setzt das Heft in die Lernumgebung ein.

Aufruf im Projektordner: python3 Begleitheft/bauen.py
Braucht einen Mac mit Google Chrome und Microsoft Word. Aus Word stammen die Schriften Calibri und
Cambria Math. Sie werden nur beim Drucken gelesen und nicht im Projekt gespeichert.
Nach jeder Änderung an Begleitheft.html neu ausführen.
"""
import base64, re, struct, subprocess, tempfile
from pathlib import Path

HIER = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WORD = Path("/Applications/Microsoft Word.app/Contents/Resources/DFonts")
SEITE = HIER.parent / "Lernumgebung" / "index.html"


def aus_sammlung(daten, tabelle=b"MATH"):
    """Holt aus einer Schriftsammlung (.ttc) die Schrift, die die gesuchte Tabelle enthält."""
    for stelle in struct.unpack(f">{struct.unpack('>I', daten[8:12])[0]}I", daten[12:12 + 4 * struct.unpack(">I", daten[8:12])[0]]):
        anzahl = struct.unpack(">H", daten[stelle + 4:stelle + 6])[0]
        eintraege = [struct.unpack(">4sIII", daten[stelle + 12 + 16 * k:stelle + 28 + 16 * k]) for k in range(anzahl)]
        if tabelle not in [e[0] for e in eintraege]:
            continue
        kopf, koerper, ort = daten[stelle:stelle + 12], b"", 12 + 16 * anzahl
        for name, summe, ab, laenge in eintraege:
            kopf += struct.pack(">4sIII", name, summe, ort + len(koerper), laenge)
            koerper += daten[ab:ab + laenge] + b"\0" * (-laenge % 4)
        return kopf + koerper
    raise SystemExit("Cambria Math nicht gefunden")


def vorlage(ordner):
    """Schreibt die Druckvorlage mit eingebetteten Schriften in einen temporären Ordner."""
    stil = ""
    for name, dicke, art, daten in (("Calibri", 400, "normal", (WORD / "Calibri.ttf").read_bytes()),
                                    ("Calibri", 700, "normal", (WORD / "Calibrib.ttf").read_bytes()),
                                    ("Calibri", 400, "italic", (WORD / "Calibrii.ttf").read_bytes()),
                                    ("Cambria Math", 400, "normal", aus_sammlung((WORD / "Cambria.ttc").read_bytes()))):
        stil += (f'@font-face{{font-family:"{name}";font-weight:{dicke};font-style:{art};'
                 f'src:url(data:font/ttf;base64,{base64.b64encode(daten).decode()})}}\n')
    text = (HIER / "Begleitheft.html").read_text(encoding="utf-8")
    assert text.count("/*SCHRIFTEN*/") == 1
    ziel = Path(ordner) / "vorlage.html"
    ziel.write_text(text.replace("/*SCHRIFTEN*/", stil), encoding="utf-8")
    return ziel.as_uri()


def drucken(quelle, ziel):
    with tempfile.TemporaryDirectory() as profil:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--disable-pdf-tagging", "--no-pdf-header-footer",
                        "--virtual-time-budget=5000", f"--user-data-dir={profil}", f"--print-to-pdf={ziel}", quelle],
                       check=True, capture_output=True, timeout=60)
    print(ziel.name, ziel.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    heft = HIER / "Begleitheft_Newton-Verfahren.pdf"
    with tempfile.TemporaryDirectory() as ordner:
        quelle = vorlage(ordner)
        drucken(quelle, heft)
        drucken(quelle + "?loesung", HIER / "Begleitheft_Loesungen.pdf")
    html = SEITE.read_text(encoding="utf-8")
    neu, zahl = re.subn(r'(<script type="text/plain" id="bhpdf">)[^<]*(</script>)',
                        lambda m: m[1] + base64.b64encode(heft.read_bytes()).decode() + m[2], html)
    assert zahl == 1, "Platz für das Heft in der Lernumgebung nicht gefunden"
    SEITE.write_text(neu, encoding="utf-8")
    print("In die Lernumgebung eingesetzt")
