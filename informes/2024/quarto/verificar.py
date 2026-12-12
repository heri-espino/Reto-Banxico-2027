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
from verificar_notas import audit

with ZipFile(base.with_suffix(".docx")) as z:
    root = ET.fromstring(z.read("word/document.xml"))
    settings = ET.fromstring(z.read("word/settings.xml"))
    styles = ET.fromstring(z.read("word/styles.xml"))
    cols = list(root.iter(w + "cols"))
    assert cols and all(c.get(w + "num") == "2" for c in cols)
    assert settings.find(w + "evenAndOddHeaders") is not None
    normal = next(s for s in styles.iter(w + "style") if s.get(w + "styleId") == "Normal")
    assert normal.find(f"{w}rPr/{w}rFonts").get(w + "ascii") == "Poppins"
    assert normal.find(f"{w}rPr/{w}sz").get(w + "val") == "18"
    assert normal.find(f"{w}pPr/{w}spacing").get(w + "line") == "240"
    assert settings.find(w + "autoHyphenation").get(w + "val") == "0"
    assert normal.find(f"{w}pPr/{w}suppressAutoHyphens").get(w + "val") == "1"
    assert normal.find(f"{w}pPr/{w}wordWrap").get(w + "val") == "0"
    assert normal.find(f"{w}pPr/{w}jc").get(w + "val") == "both"
    for style_id, size in (("FootnoteText", "15"), ("GraphNote", "15"), ("Caption", "16"), ("ImageCaption", "16")):
        st = next(s for s in styles.iter(w + "style") if s.get(w + "styleId") == style_id)
        assert st.find(f"{w}rPr/{w}sz").get(w + "val") == size, style_id
    assert not list(root.iter(w + "softHyphen"))
    assert settings.find(f"{w}footnotePr/{w}pos").get(w + "val") == "pageBottom"
    for sect in root.iter(w + "sectPr"):
        assert sect.find(f"{w}footnotePr/{w}pos").get(w + "val") == "pageBottom"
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
    spans = [s for page in pdf for b in page.get_text("dict")["blocks"]
             for line in b.get("lines", []) for s in line["spans"]]
    body = [s for s in spans if "En el transcurso" in s["text"]]
    assert body and all(abs(s["size"] - 9) < .15 and "Poppins" in s["font"] for s in body), body
    graph_notes = [s for s in spans if "Fuente: Elaboración" in s["text"]]
    assert graph_notes and all(abs(s["size"] - 7.5) < .15 for s in graph_notes), graph_notes[:3]
    footnotes = [s for s in spans if "Fondo Monetario Internacional (2023a)" in s["text"]]
    assert footnotes and all(abs(s["size"] - 7.5) < .15 for s in footnotes), footnotes
    import re
    manuscript = base.with_suffix(".markdown").read_text(encoding="utf-8").casefold()
    vocabulary = set(re.findall(r"[^\W\d_]+", manuscript))
    possible = []
    for idx, page in enumerate(pdf):
        for block in page.get_text("dict")["blocks"]:
            lines = block.get("lines", [])
            for left, right in zip(lines, lines[1:]):
                t1 = "".join(s["text"] for s in left["spans"]).strip()
                t2 = "".join(s["text"] for s in right["spans"]).strip()
                m1 = re.search(r"([^\W\d_]+)[-\u00ad\u2010]$", t1)
                m2 = re.match(r"([^\W\d_]+)", t2)
                if m1 and m2:
                    a, b = m1.group(1).casefold(), m2.group(1).casefold()
                    if a + b in vocabulary and a + "-" + b not in manuscript:
                        possible.append({"page": idx + 1, "word": a + b})
    print("Posibles particiones automáticas:", possible)
    assert not possible, possible
    footnote_audit = audit(pdf, columns=2, margin=50.4, bottom=61.2,
                          note_size=7.5, preview_prefix="editorial")
    summary = {"docx_footnote_position": "pageBottom", "pdf_footnote_audit": footnote_audit, "pdf_measured_body_pt": body[0]["size"], "pdf_measured_graph_note_pt": graph_notes[0]["size"], "pdf_measured_footnote_pt": footnotes[0]["size"], "possible_hyphenated_words": possible, "pdf_pages": len(pdf), "pdf_fonts": fonts, "pages": pages,
               "docx_columns": 2, "docx_font": "Poppins", "docx_font_pt": 9, "note_font_pt": 7.5, "caption_font_pt": 8, "auto_hyphenation": False,
               "footnotes": 53, "svg_minimum": 63,
               "bytes": {ext: base.with_suffix(ext).stat().st_size for ext in (".markdown", ".docx", ".pdf")}}
    (qa / "resumen.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
