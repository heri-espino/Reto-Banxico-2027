"""Prepara referencia Word y fuente Quarto específica para cada formato."""
import argparse
import re
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt

HERE = Path(__file__).resolve().parent


def reference():
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)
    for style in doc.styles:
        if style.type == WD_STYLE_TYPE.PARAGRAPH:
            style.font.name = "Arial"
            style.font.size = Pt(12)
    for name in ("Normal", "Body Text", "First Paragraph"):
        if name not in doc.styles:
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = doc.styles[name]
        if name != "Normal":
            style.base_style = doc.styles["Normal"]
        style.paragraph_format.line_spacing = 2
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        style.paragraph_format.space_after = Pt(0)
    for name in ("Caption", "Image Caption", "Footnote Text"):
        if name not in doc.styles:
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = doc.styles[name]
        style.font.name = "Arial"
        style.font.size = Pt(10)
        style.paragraph_format.line_spacing = 1
        style.paragraph_format.space_after = Pt(4)
    doc.save(HERE / "referencia.docx")


def prepare(fmt):
    source = (HERE / "folio_2954713.markdown").read_text(encoding="utf-8")
    if fmt == "pdf":
        source = re.sub(r"graficas/svg/([^)\s]+)\.svg", r"graficas/pdf/\1.pdf", source)
    for path in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", source):
        if not (HERE / path).is_file():
            raise FileNotFoundError(path)
    (HERE / "folio_2954713.qmd").write_text(source, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("format", choices=["docx", "pdf"])
    args = parser.parse_args()
    reference()
    prepare(args.format)
