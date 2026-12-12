"""Validar la variante de entrega y registrar dimensiones reales del PDF."""
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pymupdf
from verificar_notas import audit

HERE = Path(__file__).resolve().parent
BASE = HERE / "folio_2954713_entrega"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
with ZipFile(BASE.with_suffix(".docx")) as z:
    root = ET.fromstring(z.read("word/document.xml"))
    settings = ET.fromstring(z.read("word/settings.xml"))
    styles = ET.fromstring(z.read("word/styles.xml"))
    normal = next(s for s in styles.iter(W+"style") if s.get(W+"styleId") == "Normal")
    assert normal.find(f"{W}rPr/{W}sz").get(W+"val") == "24"
    assert normal.find(f"{W}rPr/{W}rFonts").get(W+"ascii") == "Poppins"
    assert normal.find(f"{W}pPr/{W}spacing").get(W+"line") == "480"
    assert normal.find(f"{W}pPr/{W}jc").get(W+"val") == "both"
    assert settings.find(W+"autoHyphenation").get(W+"val") == "0"
    assert not list(root.iter(W+"headerReference"))
    assert settings.find(f"{W}footnotePr/{W}pos").get(W+"val") == "pageBottom"
    for sect in root.iter(W+"sectPr"):
        assert sect.find(f"{W}footnotePr/{W}pos").get(W+"val") == "pageBottom"
        assert sect.find(W+"cols").get(W+"num") == "1"
        size = sect.find(W+"pgSz")
        assert size.get(W+"w") == "12240" and size.get(W+"h") == "15840"
        assert {x.get(W+"type") for x in sect.findall(W+"footerReference")} == {"default"}
    footer = [ET.fromstring(z.read(n)) for n in z.namelist() if re.fullmatch(r"word/footer\d+\.xml", n)]
    assert any(any(x.get(W+"instr") == "PAGE" for x in f.iter(W+"fldSimple"))
               and any(x.get(W+"val") == "right" for x in f.iter(W+"jc")) for f in footer)
    assert len(list(root.iter(W+"footnoteReference"))) == 53
    svg = len([n for n in z.namelist() if n.startswith("word/media/") and n.endswith(".svg")])
    assert svg >= 63
    for style_id, value in (("FootnoteText", "18"), ("GraphNote", "18"), ("Caption", "20")):
        style = next(s for s in styles.iter(W+"style") if s.get(W+"styleId") == style_id)
        assert style.find(f"{W}rPr/{W}sz").get(W+"val") == value
    text = "".join(x.text or "" for x in root.iter(W+"t"))
    assert "10.75%" in text and "11.00%" in text

qa = HERE / "qa"
qa.mkdir(exist_ok=True)
with pymupdf.open(BASE.with_suffix(".pdf")) as pdf:
    all_spans = [s for p in pdf for b in p.get_text("dict")["blocks"]
                 for line in b.get("lines", []) for s in line["spans"]]
    body = [s for s in all_spans if "En el transcurso" in s["text"]]
    assert body and all(abs(s["size"]-12)<.15 and "Poppins" in s["font"] for s in body), body
    notes = [s for s in all_spans if "Fuente: Elaboración" in s["text"]]
    assert notes and all(abs(s["size"]-9)<.15 for s in notes), notes[:3]
    foot = [s for s in all_spans if "Fondo Monetario Internacional (2023a)" in s["text"]]
    assert foot and all(abs(s["size"]-9)<.15 for s in foot), foot
    pages = []
    for i, page in enumerate(pdf, 1):
        assert abs(page.rect.width-612)<1 and abs(page.rect.height-792)<1
        words = page.get_text("words")
        nums = [v for v in words if v[1]>page.rect.height-65 and v[4]==str(i) and v[0]>page.rect.width*.7]
        assert nums, f"Página {i}: falta número inferior derecho"
        pages.append({"page": i, "page_number_x": nums[-1][0]})
        if i <= 4 or i == len(pdf):
            page.get_pixmap(matrix=pymupdf.Matrix(1.4, 1.4), alpha=False).save(qa/f"entrega-{i:02}.png")
    content = re.sub(r"\s+", "", "".join(p.get_text() for p in pdf))
    assert "10.75%" in content and "11.00%" in content
    footnote_audit = audit(pdf, columns=1, margin=79.2, bottom=75.6,
                          note_size=9, preview_prefix="entrega")
    summary = {"docx_footnote_position":"pageBottom","pdf_footnote_audit":footnote_audit,"edition":"entrega", "pdf_pages":len(pdf), "pdf_body_pt":body[0]["size"],
               "pdf_graph_note_pt":notes[0]["size"], "pdf_footnote_pt":foot[0]["size"],
               "docx_body_pt":12,"docx_columns":1,"docx_line_spacing":2,
               "docx_header":False,"auto_hyphenation":False,"footnotes":53,"svg_count":svg,
               "pages":pages,"bytes":{ext:BASE.with_suffix(ext).stat().st_size for ext in (".docx",".pdf")}}
    (qa/"resumen_entrega.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False))
