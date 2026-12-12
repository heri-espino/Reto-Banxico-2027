"""Comparación controlada del cuerpo tipográfico; compila seis DOCX y PDF con Quarto."""
import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import pymupdf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPORT = ROOT / "informes/2024/quarto"
OUT = HERE / "resultados"
SIZES = (6, 7, 8, 9, 10, 11)
STEM = "folio_2954713"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
EXCERPT = "En el transcurso de 2023"


def change(path, before, after):
    text = path.read_text(encoding="utf-8")
    if text.count(before) != 1:
        raise RuntimeError(f"Ha cambiado la plantilla: {path.name}: {before!r}")
    path.write_text(text.replace(before, after), encoding="utf-8")


def configure(work, size):
    for name in (f"{STEM}.markdown", "preparar.py", "finalizar_word.py", "estilo.tex"):
        shutil.copy2(REPORT / name, work / name)
    shutil.copytree(REPORT / "assets", work / "assets")
    change(work / "preparar.py", "set_font(style, 12, color=RGBColor(0, 0, 0))",
           f"set_font(style, {size}, color=RGBColor(0, 0, 0))")
    # Los dos valores corresponden a sz y szCs de docDefaults.
    change(work / "finalizar_word.py", 'size.set(w + "val", "24")\n                        for size in defaults.iter(w + "szCs"):\n                            size.set(w + "val", "24")',
           f'size.set(w + "val", "{2 * size}")\n                        for size in defaults.iter(w + "szCs"):\n                            size.set(w + "val", "{2 * size}")')
    # article admite solo 10, 11 y 12 pt como opciones de clase.
    # Fijamos la clase en 12 pt para no alterar títulos, notas, cabeceras ni geometría.
    # Redefinimos solamente normalsize; las otras declaraciones conservan su escala.
    baseline = size * (14.5 / 12)
    latex = (
        "\n% Experimento: solo el cuerpo del documento.\n"
        "\\makeatletter\n"
        "\\AddToHook{begindocument/end}{%\n"
        "  \\let\\retooriginalnormalsize\\normalsize\n"
        "  \\renewcommand{\\normalsize}{\\retooriginalnormalsize"
        f"\\@setfontsize\\normalsize{{{size}bp}}{{{baseline:.5f}bp}}"
        "}%\n"
        "  \\normalsize\n"
        "}\n"
        "\\makeatother\n"
    )
    with (work / "estilo.tex").open("a", encoding="utf-8") as f:
        f.write(latex)
    # Conservar los tamaños absolutos de títulos y pies de la versión de referencia.


def render(quarto, work, fmt):
    subprocess.run([sys.executable, "preparar.py", fmt], cwd=work, check=True)
    cmd = [quarto, "render", f"{STEM}.qmd", "--to", fmt]
    subprocess.run(cmd, cwd=work, check=True,
                   shell=os.name == "nt" and Path(quarto).suffix.lower() in (".cmd", ".bat"))
    if fmt == "docx":
        subprocess.run([sys.executable, "finalizar_word.py"], cwd=work, check=True)
    file = work / f"{STEM}.{fmt}"
    if not file.is_file():
        raise FileNotFoundError(file)
    return file


def word_check(file, size):
    with ZipFile(file) as z:
        styles = ET.fromstring(z.read("word/styles.xml"))
        doc = ET.fromstring(z.read("word/document.xml"))
        normal = next(s for s in styles.iter(W + "style") if s.get(W + "styleId") == "Normal")
        assert normal.find(f"{W}rPr/{W}sz").get(W + "val") == str(2 * size)
        assert normal.find(f"{W}rPr/{W}rFonts").get(W + "ascii") == "Poppins"
        assert normal.find(f"{W}pPr/{W}spacing").get(W + "line") == "240"
        cols = list(doc.iter(W + "cols"))
        assert cols and all(x.get(W + "num") == "2" for x in cols)
        assert len(list(doc.iter(W + "footnoteReference"))) == 53
        svg = [n for n in z.namelist() if n.startswith("word/media/") and n.endswith(".svg")]
        assert len(svg) >= 63
        found = False
        for p in doc.iter(W + "p"):
            text = "".join(t.text or "" for t in p.iter(W + "t"))
            if text.startswith(EXCERPT):
                found = True
                # Los runs del primer párrafo no deben anular el tamaño del cuerpo.
                for run in p.findall(W + "r"):
                    if not "".join(t.text or "" for t in run.iter(W + "t")).strip():
                        continue
                    sz = run.find(f"{W}rPr/{W}sz")
                    assert sz is None or sz.get(W + "val") == str(size * 2), ET.tostring(run)
                break
        assert found, "No se encontró el párrafo de control"
        return len(svg)


def pdf_check(file, size):
    with pymupdf.open(file) as pdf:
        spans = [s for b in pdf[0].get_text("dict")["blocks"] if "lines" in b
                 for line in b["lines"] for s in line["spans"]]
        found = [s for s in spans if "En el transcurso" in s["text"]]
        assert found, "No se encontró el párrafo de control PDF"
        assert all(abs(s["size"] - size) < .20 and "Poppins" in s["font"] for s in found), found
        text = " ".join(p.get_text() for p in pdf)
        compact = re.sub(r"\s+", "", text)
        assert "10.75%" in compact and "11.00%" in compact, "Texto de control incompleto: " + repr(text[-3500:])
        return len(pdf), round(found[0]["size"], 3)


def preview(rows):
    # Una hoja panorámica y después páginas iniciales en tamaño completo, sin rasterizar.
    with pymupdf.open() as comp:
        cols, rows_n = 3, 2
        cell_w, cell_h = 312, 425
        sheet = comp.new_page(width=cols * cell_w + 24, height=rows_n * cell_h + 55)
        sheet.insert_text((16, 25), "Reto Banxico | Poppins body size comparison", fontsize=15, fontname="hebo")
        for i, row in enumerate(rows):
            x = 12 + (i % cols) * cell_w
            y = 42 + (i // cols) * cell_h
            sheet.insert_text((x + 8, y + 13), f'{row["body_pt"]} pt | {row["pdf_pages"]} pages',
                              fontsize=12, fontname="hebo")
            box = pymupdf.Rect(x + 8, y + 21, x + cell_w - 8, y + cell_h - 12)
            with pymupdf.open(OUT / row["pdf"]) as source:
                sheet.show_pdf_page(box, source, 0)
            sheet.draw_rect(box, color=(.75, .75, .75), width=.5)
        # Vista general rasterizada para revisión rápida y comparador vectorial.
        sheet.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5), alpha=False).save(OUT / "comparacion.png")
        for row in rows:
            with pymupdf.open(OUT / row["pdf"]) as source:
                p = comp.new_page(width=source[0].rect.width, height=source[0].rect.height + 24)
                p.insert_text((16, 17), f'Poppins {row["body_pt"]} pt | {row["pdf_pages"]} pages total',
                              fontsize=10, fontname="hebo")
                p.show_pdf_page(pymupdf.Rect(0, 24, p.rect.width, p.rect.height), source, 0)
        comp.save(OUT / "comparacion.pdf", garbage=4, deflate=True)


def main(quarto):
    OUT.mkdir(exist_ok=True)
    rows = []
    source_hash = hashlib.sha256((REPORT / f"{STEM}.markdown").read_bytes()).hexdigest()
    for size in SIZES:
        print(f"\n=== Poppins {size} pt ===", flush=True)
        # Misma profundidad que quarto: las rutas ../../../graficas siguen válidas.
        with tempfile.TemporaryDirectory(prefix="quarto-font-", dir=REPORT.parent) as temp:
            work = Path(temp)
            configure(work, size)
            word = render(quarto, work, "docx")
            pdf = render(quarto, work, "pdf")
            # Conservar salidas incluso si falla una validación posterior.
            shutil.copy2(word, OUT / f"poppins-{size:02}pt.docx")
            shutil.copy2(pdf, OUT / f"poppins-{size:02}pt.pdf")
            svg = word_check(word, size)
            pages, measured = pdf_check(pdf, size)
            row = {"body_pt": size, "pdf_pages": pages, "pdf_measured_pt": measured,
                   "docx_bytes": word.stat().st_size, "pdf_bytes": pdf.stat().st_size,
                   "svg_count": svg, "docx": f"poppins-{size:02}pt.docx", "pdf": f"poppins-{size:02}pt.pdf"}
            shutil.copy2(word, OUT / row["docx"])
            shutil.copy2(pdf, OUT / row["pdf"])
            rows.append(row)
            print(json.dumps(row), flush=True)
            (OUT / "resumen.json").write_text(json.dumps({"source_sha256": source_hash, "results": rows}, indent=2) + "\n", encoding="utf-8")
    with (OUT / "resumen.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    preview(rows)
    print("Comparación completa.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quarto", default=shutil.which("quarto") or "quarto")
    main(parser.parse_args().quarto)
