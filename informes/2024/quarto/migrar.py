"""Migra el DOCX histórico exacto a Markdown sin cambiar el análisis económico."""
import hashlib
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ORIGINAL = HERE.parent / "folio/documentos_editables/folio_2954713.docx"
SOURCE = HERE / "folio_2954713.markdown"
SHA256 = "aba6e24624388f2fa1eb5d4c98585b29ad31bc92605066c1e9b92609a558f928"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
      "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006"}
W = "{" + NS["w"] + "}"
HEADINGS = {17: "#", 18: "##", 60: "##", 89: "##", 111: "#",
            112: "##", 166: "##", 181: "##", 210: "#"}
OVERRIDES = {
    12: ("g013b", "g013a"), 13: ("g014",), 14: ("g015a", "g015b"),
    15: ("g012",), 23: ("g023a", "g023b"), 32: ("g033",),
    33: ("g032",), 44: ("g045",), 45: ("g044",),
    59: ("g059_var_inflacion_mexico",),
    60: ("g060_regimenes_inflacion_mexico",),
}
PANEL = {
    12: ("2 años", "10 años"),
    14: ("Economías avanzadas", "Economías emergentes"),
    23: ("Total, actividades secundarias y actividades terciarias", "Actividades primarias"),
}
HEADER = """---
title: "Trabajo de investigación — Reto Banxico 2024"
subtitle: "Folio 2954713 · edición histórica remaquetada"
lang: es
number-sections: true
fig-cap-location: top
crossref:
  fig-title: "Gráfica"
  fig-prefix: "Gráfica"
format:
  docx:
    reference-doc: referencia.docx
  pdf:
    documentclass: article
    classoption: [twocolumn, twoside]
    papersize: letter
    # Clase base; estilo.tex fija el cuerpo efectivo a 9 bp.
    fontsize: 12pt
    geometry:
      - inner=0.70in
      - outer=0.70in
      - top=0.95in
      - bottom=0.85in
      - headheight=16pt
    linestretch: 1
    pdf-engine: xelatex
    mainfont: Poppins-Regular.ttf
    mainfontoptions:
      - Path=fonts/
      - BoldFont=Poppins-Bold.ttf
      - ItalicFont=Poppins-Italic.ttf
      - BoldItalicFont=Poppins-BoldItalic.ttf
    include-in-header: estilo.tex
    fig-pos: H
---
"""


def clean(s):
    return s.replace("\u00ad", "").replace("\u00a0", " ").strip()


def text(p):
    return clean("".join(t.text or "" for t in p.iter(W + "t")))


def paragraph(p, note_ids):
    parts = []
    for r in p.findall("w:r", NS):
        for node in r:
            if node.tag == W + "t":
                value = node.text or ""
                if not re.fullmatch(r"\d+F", value):
                    parts.append(value)
            elif node.tag == W + "footnoteReference":
                note = node.get(W + "id")
                if note not in note_ids:
                    note_ids[note] = len(note_ids) + 1
                parts.append(f"[^{note_ids[note]}]")
            elif node.tag in (W + "tab", W + "br"):
                parts.append(" ")
    return clean("".join(parts))


def chart_path(prefix):
    folder = ROOT / "graficas/svg"
    exact = folder / (prefix + ".svg")
    matches = [exact] if exact.exists() else list(folder.glob(prefix + "_*.svg"))
    if len(matches) != 1:
        raise ValueError(f"Figura ambigua o ausente: {prefix}: {matches}")
    return "../../../graficas/svg/" + matches[0].name


def graph(number, lines):
    pos = next((i for i, line in enumerate(lines) if re.match(
        r"(?i)^(?:fuente:|nota:|a\.\s*e\.|[12]/|p/|cifras |el área sombreada)", line
    )), len(lines))
    if pos < len(lines) and lines[pos].lower() in ("cifras en por ciento",):
        pos += 1
    caption = " — ".join(lines[:pos]).replace("[", r"\[").replace("]", r"\]")
    notes = lines[pos:]
    prefixes = OVERRIDES.get(number, (f"g{number:03}",))
    if len(prefixes) == 1:
        out = f"![{caption}]({chart_path(prefixes[0])}){{#fig-g{number:02} width=82%}}"
    else:
        panels = []
        for letter, prefix, label in zip("ab", prefixes, PANEL[number], strict=True):
            panels.append(f"![{label}]({chart_path(prefix)}){{#fig-g{number:02}{letter} width=95%}}")
        out = (
            f'::: {{#fig-g{number:02} layout-ncol=2}}\n'
            + "\n\n".join(panels) + f"\n\n{caption}\n:::"
        )
    if notes:
        out += "\n\n" + "\n\n".join(f"*{n}*" for n in notes)
    return out


def migrate():
    if hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() != SHA256:
        raise ValueError("El DOCX fuente no coincide con el archivo histórico auditado.")
    note_ids = {}
    seen = []
    blocks = [HEADER]
    with ZipFile(ORIGINAL) as z:
        body = ET.fromstring(z.read("word/document.xml")).find("w:body", NS)
        notes = ET.fromstring(z.read("word/footnotes.xml"))
        for index, p in enumerate(body):
            if p.tag != W + "p":
                continue
            boxes = p.findall(".//mc:Choice//w:txbxContent", NS)
            if boxes:
                charts = {}
                active = None
                for box in boxes:
                    lines = [text(q) for q in box.findall("w:p", NS)]
                    for line in filter(None, lines):
                        match = re.fullmatch(r"Gráfica\s+(\d+)", line)
                        if match:
                            active = int(match.group(1))
                            charts[active] = []
                        elif re.match(r"^[ab]\)", line):
                            continue
                        elif active is not None and line not in ("dd", "Canadá."):
                            charts[active].append(line)
                for number, lines in sorted(charts.items()):
                    seen.append(number)
                    blocks.append(graph(number, lines))
            elif index == 175:
                asset = HERE / "assets" / "expectativas-alternativa-2024.png"
                asset.parent.mkdir(exist_ok=True)
                asset.write_bytes(z.read("word/media/image65.png"))
                blocks.append('![](assets/expectativas-alternativa-2024.png){width=82%}\n\n'
                              '*Gráfica complementaria sin numeración en el original (escala alternativa).*')
            else:
                value = paragraph(p, note_ids)
                if not value or index == 1:
                    continue
                if index in HEADINGS:
                    if index == 166:
                        value = value.removeprefix("2.2. ")
                    value = HEADINGS[index] + " " + value
                else:
                    value = re.sub(r"\bGráfica (\d{1,2})([ab])?\b",
                                   lambda m: "@fig-g" + m[1].zfill(2) + (m[2] or ""), value)
                blocks.append(value)
        if seen != list(range(1, 61)):
            raise ValueError(f"Numeración no reproducida: {seen}")
        if len(note_ids) != 53:
            raise ValueError(f"Se esperaban 53 notas, se obtuvieron {len(note_ids)}")
        for node in notes:
            key = node.get(W + "id")
            if key in note_ids:
                value = " ".join(text(q) for q in node.findall("w:p", NS)).strip()
                blocks.append(f"[^{note_ids[key]}]: {value}")
    SOURCE.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")
    print(f"{SOURCE.name}: {len(seen)} gráficas numeradas, {len(note_ids)} notas al pie")


if __name__ == "__main__":
    migrate()
