"""Configura el diseño editorial común y prepara la fuente Quarto por formato."""
import argparse
import os
import re
import shutil
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

from retobanxico.graficas.fuentes import instalar

HERE = Path(__file__).resolve().parent
FONT = "Poppins"
EDICION = os.environ.get("RETO_EDICION", "editorial")
if EDICION not in ("editorial", "entrega"):
    raise ValueError(f"Edición desconocida: {EDICION}")
ENTREGA = EDICION == "entrega"
STEM = "folio_2954713_entrega" if ENTREGA else "folio_2954713"
REF = "referencia_entrega.docx" if ENTREGA else "referencia.docx"
BODY_PT = 12 if ENTREGA else 9
NOTE_PT = 9 if ENTREGA else 7.5
CAPTION_PT = 10 if ENTREGA else 8
BODY_SPACING = 2 if ENTREGA else 1
BLUE = RGBColor.from_string("1B2E49")
MARGIN = 1.10 if ENTREGA else 0.70
GAP = 0.35
COLUMN = 8.5 - 2 * MARGIN if ENTREGA else (8.5 - 2 * MARGIN - GAP) / 2
FOLIO = "Folio 2954713"
FOOTER = "Reto Banxico 2024"


def fonts():
    """Copia las fuentes verificadas a una ruta relativa para XeLaTeX."""
    cache = instalar()
    dest = HERE / "fonts"
    dest.mkdir(exist_ok=True)
    for file in cache.glob("*.ttf"):
        shutil.copy2(file, dest / file.name)


def set_font(style, size=None, bold=None, color=None):
    style.font.name = FONT
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if color is not None:
        style.font.color.rgb = color
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is not None:
        for attr in tuple(rf.attrib):
            if "theme" in attr.lower():
                del rf.attrib[attr]
        for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
            rf.set(qn("w:" + attr), FONT)


def field(paragraph):
    run = paragraph.add_run()
    node = OxmlElement("w:fldSimple")
    node.set(qn("w:instr"), "PAGE")
    value = OxmlElement("w:r")
    text = OxmlElement("w:t")
    text.text = "1"
    value.append(text)
    node.append(value)
    run._r.addnext(node)


def header_footer(section, odd):
    header = section.header if odd else section.even_page_header
    footer = section.footer if odd else section.even_page_footer
    header.is_linked_to_previous = False
    footer.is_linked_to_previous = False
    h = header.paragraphs[0]
    h.clear()
    h.style = "Header"
    h.alignment = WD_ALIGN_PARAGRAPH.RIGHT if odd else WD_ALIGN_PARAGRAPH.LEFT
    h.add_run(FOLIO)
    p = footer.paragraphs[0]
    p.clear()
    p.style = "Footer"
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    tabs = p.paragraph_format.tab_stops
    tabs.clear_all()
    width = 8.5 - 2 * MARGIN
    tabs.add_tab_stop(Inches(width / 2), WD_TAB_ALIGNMENT.CENTER)
    tabs.add_tab_stop(Inches(width), WD_TAB_ALIGNMENT.RIGHT)
    if odd:
        p.add_run("\t" + FOOTER + "\t")
        field(p)
    else:
        field(p)
        p.add_run("\t" + FOOTER)


def whole_words(ppr):
    """No dividir palabras por guiones automáticos ni por caracteres."""
    for tag, value, successors in (
        ("suppressAutoHyphens", "1", ("kinsoku", "wordWrap", "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange")),
        ("wordWrap", "0", ("overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange")),
    ):
        node = ppr.find(qn("w:" + tag))
        if node is None:
            node = OxmlElement("w:" + tag)
            ppr.insert_element_before(node, *("w:" + name for name in successors))
        node.set(qn("w:val"), value)


def footnotes_at_bottom(parent):
    """Conservar las propiedades de numeración; fijar la ubicación de notas."""
    props = parent.find(qn("w:footnotePr"))
    if props is None:
        props = OxmlElement("w:footnotePr")
        parent.insert_element_before(
            props, "w:endnotePr", "w:type", "w:pgSz", "w:pgMar",
            "w:cols", "w:compat", "w:docVars", "w:rsids", "w:themeFontLang"
        )
    pos = props.find(qn("w:pos"))
    if pos is None:
        pos = OxmlElement("w:pos")
        props.insert(0, pos)
    pos.set(qn("w:val"), "pageBottom")


def layout(doc):
    """Aplicar estilos y secciones a la referencia y al DOCX real."""
    for style in doc.styles:
        if style.type in (WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER):
            set_font(style)
    for name in ("Normal", "Body Text", "First Paragraph"):
        if name not in doc.styles:
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = doc.styles[name]
        if name != "Normal":
            style.base_style = doc.styles["Normal"]
        set_font(style, BODY_PT, color=RGBColor(0, 0, 0))
        pf = style.paragraph_format
        pf.line_spacing = BODY_SPACING
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.space_before = Pt(0)
        pf.space_after = Pt(5)
        pf.first_line_indent = Pt(0)
        pf.keep_together = False
        pf.keep_with_next = False
    for i in range(1, 10):
        name = f"Heading {i}"
        if name not in doc.styles:
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = doc.styles[name]
        set_font(style, 14 if i == 1 else 12, True, BLUE)
        pf = style.paragraph_format
        pf.line_spacing = 1
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(0 if i == 1 else 9)
        pf.space_after = Pt(5)
        pf.keep_with_next = True
        pf.keep_together = True
        pf.page_break_before = i == 1 and not ENTREGA
    for name, size, bold, align, color in (
        ("Title", 18, True, WD_ALIGN_PARAGRAPH.CENTER, BLUE),
        ("Subtitle", 11, False, WD_ALIGN_PARAGRAPH.CENTER, BLUE),
        ("Caption", CAPTION_PT, True, WD_ALIGN_PARAGRAPH.CENTER, BLUE),
        ("Image Caption", CAPTION_PT, True, WD_ALIGN_PARAGRAPH.CENTER, BLUE),
        ("Table Caption", CAPTION_PT, True, WD_ALIGN_PARAGRAPH.CENTER, BLUE),
        ("Graph Note", NOTE_PT, False, WD_ALIGN_PARAGRAPH.JUSTIFY, RGBColor(0, 0, 0)),
        ("Footnote Text", NOTE_PT, False, WD_ALIGN_PARAGRAPH.JUSTIFY, RGBColor(0, 0, 0)),
        ("Header", 9, True, WD_ALIGN_PARAGRAPH.LEFT, BLUE),
        ("Footer", 12 if ENTREGA else 9, not ENTREGA, WD_ALIGN_PARAGRAPH.RIGHT if ENTREGA else WD_ALIGN_PARAGRAPH.LEFT, RGBColor(0, 0, 0) if ENTREGA else BLUE),
    ):
        if name not in doc.styles:
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = doc.styles[name]
        style.base_style = doc.styles["Normal"]
        set_font(style, size, bold, color)
        style.font.italic = False
        pf = style.paragraph_format
        pf.line_spacing = 1
        pf.alignment = align
        pf.space_before = Pt(0)
        pf.space_after = Pt(3 if name not in ("Header", "Footer") else 0)
        pf.first_line_indent = Pt(0)
        pf.keep_together = name in ("Caption", "Image Caption", "Table Caption")
        pf.keep_with_next = name in ("Caption", "Image Caption", "Table Caption", "Title", "Subtitle")

    for style in doc.styles:
        if style.type == WD_STYLE_TYPE.PARAGRAPH:
            whole_words(style.element.get_or_add_pPr())
    settings = doc.settings.element
    footnotes_at_bottom(settings)
    auto = settings.find(qn("w:autoHyphenation"))
    if auto is None:
        auto = OxmlElement("w:autoHyphenation")
        settings.insert_element_before(
            auto, "w:consecutiveHyphenLimit", "w:hyphenationZone",
            "w:doNotHyphenateCaps", "w:showEnvelope", "w:summaryLength",
            "w:clickAndTypeStyle", "w:defaultTableStyle", "w:evenAndOddHeaders",
            "w:compat", "w:docVars", "w:rsids", "w:themeFontLang"
        )
    auto.set(qn("w:val"), "0")
    doc.settings.odd_and_even_pages_header_footer = not ENTREGA
    for section in doc.sections:
        footnotes_at_bottom(section._sectPr)
        section.page_width, section.page_height = Inches(8.5), Inches(11)
        section.left_margin = section.right_margin = Inches(MARGIN)
        section.top_margin, section.bottom_margin = (Inches(1.10), Inches(1.05)) if ENTREGA else (Inches(.95), Inches(.85))
        section.header_distance, section.footer_distance = Inches(.45), Inches(.40)
        section.different_first_page_header_footer = False
        cols = section._sectPr.find(qn("w:cols"))
        if cols is None:
            cols = OxmlElement("w:cols")
            section._sectPr.append(cols)
        for child in list(cols):
            cols.remove(child)
        cols.set(qn("w:num"), "1" if ENTREGA else "2")
        cols.set(qn("w:space"), str(round(GAP * 1440)))
        cols.set(qn("w:equalWidth"), "1")
        cols.set(qn("w:sep"), "0")
        # Las notas nativas de Word siguen las columnas cuando no se impone otra cuenta.
        fncols = section._sectPr.find("{http://schemas.microsoft.com/office/word/2012/wordml}footnoteColumns")
        if fncols is not None:
            section._sectPr.remove(fncols)
        if ENTREGA:
            # Sin encabezados ni numeración alterna: un único campo PAGE a la derecha.
            for ref in list(section._sectPr):
                if ref.tag == qn("w:headerReference") or ref.tag == qn("w:footerReference"):
                    section._sectPr.remove(ref)
            footer = section.footer
            footer.is_linked_to_previous = False
            p = footer.paragraphs[0]
            p.clear()
            p.style = "Footer"
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            field(p)
        else:
            header_footer(section, True)
            header_footer(section, False)
    return doc


def reference():
    doc = layout(Document())
    doc.save(HERE / REF)


def prepare(fmt):
    source = (HERE / "folio_2954713.markdown").read_text(encoding="utf-8")
    if fmt == "pdf":
        source = re.sub(r"graficas/svg/([^)\s]+)\.svg", r"graficas/pdf/\1.pdf", source)
    # Eliminar únicamente guiones blandos opcionales; conservar guiones léxicos.
    source = source.replace("\u00ad", "")
    if ENTREGA:
        # Mantener las composiciones originales a dos paneles en el ancho de página.
        source = source.replace("reference-doc: referencia.docx", f"reference-doc: {REF}")
        source = source.replace("classoption: [twocolumn, twoside]", "classoption: [oneside, onecolumn]")
        source = source.replace("inner=0.70in", "left=1.10in").replace("outer=0.70in", "right=1.10in")
        source = source.replace("top=0.95in", "top=1.10in").replace("bottom=0.85in", "bottom=1.05in")
        source = source.replace("linestretch: 1", "linestretch: 2")
        source = source.replace("include-in-header: estilo.tex", "include-in-header: estilo_entrega.tex")
        source = source.replace('subtitle: "Folio 2954713 · edición histórica remaquetada"\n', "")
    else:
        # Los paneles múltiples se apilan para que los ejes se lean dentro de una columna.
        source = source.replace("layout-ncol=2", "layout-ncol=1")
        source = source.replace("width=82%", "width=100%").replace("width=95%", "width=100%")
    # Las notas de gráficas se conservan textualmente y se presentan en cuerpo pequeño.
    def notes(match):
        block = "\n\n".join(line.strip()[1:-1] for line in match[0].splitlines() if line.strip())
        if fmt == "docx":
            return '::: {custom-style="Graph Note"}\n' + block + "\n:::\n\n"
        return "```{=latex}\n\\begin{graphnote}\n```\n\n" + block + "\n\n```{=latex}\n\\end{graphnote}\n```\n\n"
    # Las notas extraídas del Word histórico son párrafos completos en cursiva.
    source = re.sub(r"(?m)(?:^\*[^*\n][^\n]*\*\n(?:\n|$))+", notes, source)
    if fmt == "pdf" and not ENTREGA:
        parts = re.split(r"(?m)(?=^# )", source)
        if len(parts) > 2:
            source = parts[0] + parts[1] + "".join(
                "```{=latex}\n\\clearpage\n```\n\n" + part for part in parts[2:]
            )
    for path in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", source):
        if not (HERE / path).is_file():
            raise FileNotFoundError(path)
    (HERE / f"{STEM}.qmd").write_text(source, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("format", choices=["docx", "pdf"])
    args = parser.parse_args()
    fonts()
    reference()
    prepare(args.format)
