"""Asegura que Pandoc no pierda la maquetación de Word y limita figuras a su columna."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt
from docx.text.paragraph import Paragraph

from preparar import HERE, COLUMN, FONT, BODY_PT, NOTE_PT, CAPTION_PT, BODY_SPACING, ENTREGA, STEM, layout, whole_words

FILE = HERE / f"{STEM}.docx"


def normalize():
    doc = layout(Document(FILE))
    first = True
    for node in doc.element.body.xpath(".//w:p"):
        p = Paragraph(node, doc)
        name = p.style.name if p.style is not None else "Normal"
        pf = p.paragraph_format
        whole_words(node.get_or_add_pPr())
        if name == "Heading 1":
            pf.page_break_before = not first and not ENTREGA
            first = False
        if node.xpath(".//w:drawing"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pf.line_spacing = 1
            pf.space_before = Pt(2)
            pf.space_after = Pt(3)
            pf.keep_together = True
        elif name in ("Normal", "Body Text", "First Paragraph", "Graph Note"):
            pf.line_spacing = 1 if name == "Graph Note" else BODY_SPACING
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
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
    if ENTREGA:
        # Ajustar paneles dentro de celdas después de normalizar la tabla.
        for shape in doc.inline_shapes:
            cells = shape._inline.xpath("ancestor::w:tc")
            if cells:
                widths = cells[0].xpath("./w:tcPr/w:tcW")
                if widths and widths[0].get(qn("w:type")) == "dxa":
                    available = max(1, int(widths[0].get(qn("w:w"))) - 150) * 635
                else:
                    available = int(Inches(COLUMN / 2 - .12))
                if shape.width > available:
                    ratio = available / shape.width
                    shape.height = round(shape.height * ratio)
                    shape.width = available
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
                if info.filename in ("word/document.xml", "word/footnotes.xml"):
                    for soft in list(root.iter(w + "softHyphen")):
                        soft.getparent().remove(soft)
                    for t in root.iter(w + "t"):
                        if t.text:
                            t.text = t.text.replace("\u00ad", "")
                    for para in root.iter(w + "p"):
                        ppr = para.find(w + "pPr")
                        ps = ppr.find(w + "pStyle") if ppr is not None else None
                        style_id = ps.get(w + "val", "") if ps is not None else ""
                        size_pt = (NOTE_PT if info.filename == "word/footnotes.xml" or style_id == "GraphNote"
                                   else CAPTION_PT if style_id in ("Caption", "ImageCaption", "TableCaption")
                                   else BODY_PT if style_id in ("", "Normal", "BodyText", "FirstParagraph") else None)
                        if size_pt is not None:
                            for run in para.findall(w + "r"):
                                rpr = run.find(w + "rPr")
                                if rpr is not None:
                                    for tag in ("sz", "szCs"):
                                        sz = rpr.find(w + tag)
                                        if sz is not None:
                                            sz.set(w + "val", str(int(2 * size_pt)))
                        if info.filename == "word/footnotes.xml":
                            if ppr is None:
                                ppr = etree.Element(w + "pPr")
                                para.insert(0, ppr)
                            for tag in ("suppressAutoHyphens", "wordWrap"):
                                prev = ppr.find(w + tag)
                                if prev is not None:
                                    ppr.remove(prev)
                            if ps is None:
                                ps = etree.Element(w + "pStyle")
                                ppr.insert(0, ps)
                            ps.set(w + "val", "FootnoteText")
                if info.filename == "word/styles.xml":
                    defaults = root.find(w + "docDefaults")
                    if defaults is not None:
                        for size in defaults.iter(w + "sz"):
                            size.set(w + "val", str(int(2 * BODY_PT)))
                        for size in defaults.iter(w + "szCs"):
                            size.set(w + "val", str(int(2 * BODY_PT)))
                data = etree.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
            out.writestr(info, data)
    tmp.replace(FILE)


if __name__ == "__main__":
    normalize()
