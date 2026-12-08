"""Gráfica 062: curva rendimientos mexico.

Ensayo de 2024, curva_rendimientos_mexico.py.
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    tabla = pd.read_csv(datos / "ensayo_hector" / "curva_de_rendimientos.csv")
    rendimiento = pd.to_numeric(tabla["Rendimiento"], errors="coerce")
    periodos = tabla.loc[rendimiento.notna(), "Periodo"]
    plazos = periodos.str.extract(r"^(\d+)([mA])$")
    meses = plazos[0].astype(int) * plazos[1].map({"m": 1, "A": 12})

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(meses, rendimiento.dropna(), marker="o")
    ax.set_xscale("log")
    ax.set_xticks(meses, periodos)
    ax.set_xlabel("Plazo (escala logarítmica)")
    ax.set_ylabel("Rendimiento (%)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(ymin=9)
    return {"g062_curva_rendimientos_mexico": fig}
