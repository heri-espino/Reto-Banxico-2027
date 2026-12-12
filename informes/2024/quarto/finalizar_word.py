"""Asegura que Pandoc no pierda la maquetación de Word y limita figuras a su columna."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt
from docx.text.paragraph import Paragraph

from preparar import HERE, COLUMN, FONT, layout

FILE = HERE / "folio_2954713.docx"


def normalize():
    doc = layout(Document(FILE))
    first = True
    for node in doc.element.body.xpath(".//w:p"):
        p = Paragraph(node, doc)
        name = p.style.name if p.style is not None else "Normal"
        pf = p.paragraph_format
        if name == "Heading 1":
            pf.page_break_before = not first
            first = False
        if node.xpath(".//w:drawing"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pf.line_spacing = 1
            pf.space_before = Pt(2)
            pf.space_after = Pt(3)
            pf.keep_together = True
        elif name in ("Normal", "Body Text", "First Paragraph", "Graph Note"):
            pf.line_spacing = 1
        if name in ("Caption", "Image Caption", "Table Caption"):
            pf.keep_with_next = True

    # Quarto puede calcular figuras y tablas usando el ancho de página, no columna.
    max_emu = int(Inches(COLUMN - .07))
    for shape in doc.inline_shapes:
        if shape.width > max_emu:
            ratio = max_emu / shape.width
            shape.height = round(shape.height * ratio)
            shape.width = max_emu
    for tbl in doc.element.body.xpath(".//w:tbl"):
        grid = tbl.find(qn("w:tblGrid"))
        if grid is None:
            continue
        columns = grid.findall(qn("w:gridCol"))
        widths = [int(c.get(qn("w:w"), "0")) for c in columns]
        limit = int((COLUMN - .04) * 1440)
        total = sum(widths)
        if total > limit:
            ratio = limit / total
            for c, w in zip(columns, widths, strict=True):
                c.set(qn("w:w"), str(round(w * ratio)))
            for cell in tbl.xpath(".//w:tcW"):
                if cell.get(qn("w:type")) == "dxa":
                    cell.set(qn("w:w"), str(round(int(cell.get(qn("w:w"))) * ratio)))
            for w in tbl.xpath("./w:tblPr/w:tblW"):
                w.set(qn("w:type"), "dxa")
                w.set(qn("w:w"), str(limit))
    doc.save(FILE)

    # Elimina fuentes de tema y valores directos heredados (incluidas notas al pie).
    # Se conserva negrita, cursiva, enlaces, campos, SVG y relaciones.
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    tmp = FILE.with_suffix(".tmp")
    with ZipFile(FILE) as source, ZipFile(tmp, "w") as out:
        for info in source.infolist():
            data = source.read(info.filename)
            if (info.filename in ("word/styles.xml", "word/document.xml", "word/footnotes.xml", "word/numbering.xml")
                    or info.filename.startswith(("word/header", "word/footer")) and info.filename.endswith(".xml")):
                root = etree.fromstring(data)
                for rf in root.iter(w + "rFonts"):
                    if rf.get(w + "ascii") in ("Symbol", "Wingdings", "Wingdings 2", "Wingdings 3"):
                        continue
                    for key in list(rf.attrib):
                        if "theme" in key.lower():
                            del rf.attrib[key]
                    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
                        rf.set(w + key, FONT)
                if info.filename == "word/styles.xml":
                    defaults = root.find(w + "docDefaults")
                    if defaults is not None:
                        for size in defaults.iter(w + "sz"):
                            size.set(w + "val", "24")
                        for size in defaults.iter(w + "szCs"):
                            size.set(w + "val", "24")
                data = etree.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
            out.writestr(info, data)
    tmp.replace(FILE)


if __name__ == "__main__":
    normalize()
