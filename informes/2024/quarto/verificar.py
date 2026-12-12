"""Validaciones estructurales mínimas del informe generado."""
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

here = Path(__file__).resolve().parent
base = here / "folio_2954713"
for extension in (".markdown", ".docx", ".pdf"):
    file = base.with_suffix(extension)
    assert file.stat().st_size > 0, file
    print(f"{file.name}: {file.stat().st_size:,} bytes")
assert base.with_suffix(".pdf").read_bytes().startswith(b"%PDF-")
with ZipFile(base.with_suffix(".docx")) as z:
    root = ET.fromstring(z.read("word/document.xml"))
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    text = " ".join(t.text or "" for t in root.iter(w + "t"))
    assert "Política monetaria" in text
    assert "10.75%" in text and "11.00%" in text
    assert len(list(root.iter(w + "footnoteReference"))) == 53
    images = [name for name in z.namelist() if name.startswith("word/media/")]
    svg = [name for name in images if name.endswith(".svg")]
    print(f"Word: {len(images)} recursos de imagen; {len(svg)} SVG")
    assert len(svg) >= 63, "Se esperaba mantener las 63 gráficas vectoriales numeradas"


# Pruebas editoriales, además de la integridad de los datos y las imágenes.
import json
import pymupdf

with ZipFile(base.with_suffix(".docx")) as z:
    root = ET.fromstring(z.read("word/document.xml"))
    settings = ET.fromstring(z.read("word/settings.xml"))
    styles = ET.fromstring(z.read("word/styles.xml"))
    cols = list(root.iter(w + "cols"))
    assert cols and all(c.get(w + "num") == "2" for c in cols)
    assert settings.find(w + "evenAndOddHeaders") is not None
    normal = next(s for s in styles.iter(w + "style") if s.get(w + "styleId") == "Normal")
    assert normal.find(f"{w}rPr/{w}rFonts").get(w + "ascii") == "Poppins"
    assert normal.find(f"{w}rPr/{w}sz").get(w + "val") == "24"
    assert normal.find(f"{w}pPr/{w}spacing").get(w + "line") == "240"
    for sect in root.iter(w + "sectPr"):
        assert {h.get(w + "type") for h in sect.findall(w + "headerReference")} >= {"default", "even"}
        assert {h.get(w + "type") for h in sect.findall(w + "footerReference")} >= {"default", "even"}

qa = here / "qa"
qa.mkdir(exist_ok=True)
with pymupdf.open(base.with_suffix(".pdf")) as pdf:
    fonts = sorted({f[3] for p in pdf for f in p.get_fonts()})
    assert any("Poppins" in f for f in fonts), fonts
    pages = []
    for idx, p in enumerate(pdf):
        words = p.get_text("words")
        # La posición de folio y número debe alternar en cada página.
        top = [x for x in words if x[1] < 65 and x[4] == "Folio"]
        bottom = [x for x in words if x[1] > p.rect.height - 65 and x[4] == str(idx + 1)]
        pages.append({"page": idx + 1, "folio_x": top[0][0] if top else None,
                      "page_number_x": bottom[0][0] if bottom else None})
        if idx < 8 or idx == len(pdf) - 1:
            p.get_pixmap(matrix=pymupdf.Matrix(1.4, 1.4), alpha=False).save(qa / f"pagina-{idx+1:02}.png")
    summary = {"pdf_pages": len(pdf), "pdf_fonts": fonts, "pages": pages,
               "docx_columns": 2, "docx_font": "Poppins", "docx_font_pt": 12,
               "footnotes": 53, "svg_minimum": 63,
               "bytes": {ext: base.with_suffix(ext).stat().st_size for ext in (".markdown", ".docx", ".pdf")}}
    (qa / "resumen.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
