"""Auditoría geométrica del separador y las notas al pie en el PDF compilado."""
from pathlib import Path

import pymupdf


def audit(pdf, *, columns, margin, bottom, note_size, preview_prefix):
    """Comprueba la última línea de cada bloque de notas junto al margen inferior.

    Identifica la regla tipográfica de 0.33 * columnwidth y 0.4 pt, no las
    líneas de las gráficas. Las coordenadas PDF se expresan en puntos.
    La tolerancia contempla la caja de fuente y el redondeo de TeX.
    """
    result = []
    examples = []
    for idx, page in enumerate(pdf):
        width = (page.rect.width - 2 * margin - (columns - 1) * 25.2) / columns
        starts = [margin + i * (width + 25.2) for i in range(columns)]
        target = page.rect.height - bottom
        lines = [line for block in page.get_text("dict")["blocks"]
                 for line in block.get("lines", [])]
        for drawing in page.get_drawings():
            rect = drawing["rect"]
            if abs(rect.width - .33 * width) > 1 or rect.height > 1.2:
                continue
            col = next((i for i, x in enumerate(starts) if abs(rect.x0 - x) < 1.5), None)
            if col is None or rect.y0 < 70 or rect.y0 > target:
                continue
            x = starts[col]
            candidates = [line for line in lines
                          if x - 2 <= line["bbox"][0] < x + width
                          and rect.y0 <= line["bbox"][1] + 2
                          and line["bbox"][3] <= target + 15
                          and any(abs(s["size"] - note_size) < .15
                                  for s in line["spans"])]
            if not candidates:
                continue
            last = max(line["bbox"][3] for line in candidates)
            # Un pie al fondo tiene su última línea a pocos puntos del límite.
            delta = target - last
            result.append({"page": idx + 1, "column": col + 1,
                           "rule_y": round(rect.y0, 2), "last_note_y": round(last, 2),
                           "bottom_target_y": round(target, 2),
                           "distance_to_bottom_pt": round(delta, 2)})
            preceding = [line["bbox"][3] for line in lines
                         if x - 2 <= line["bbox"][0] < x + width
                         and 65 < line["bbox"][3] < rect.y0]
            if preceding:
                examples.append((rect.y0 - max(preceding), idx))
    assert result, "No se detectaron separadores de notas al pie"
    assert all(-15 <= row["distance_to_bottom_pt"] <= 18 for row in result), result
    if examples:
        _, idx = max(examples)
        qa = Path(__file__).resolve().parent / "qa"
        qa.mkdir(exist_ok=True)
        pdf[idx].get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6), alpha=False).save(
            qa / f"{preview_prefix}-notas-pagina-{idx+1:02}.png")
    return {"blocks_checked": len(result), "blocks": result,
            "max_distance_to_bottom_pt": max(row["distance_to_bottom_pt"] for row in result)}
