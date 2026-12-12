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
