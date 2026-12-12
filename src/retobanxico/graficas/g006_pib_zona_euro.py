"""Gráfica 006: pib zona euro.

Cuaderno consolidado de 2024, celda 13 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024

from .ejes import marcar_barras_recortadas, ticks_anuales_indexados


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    pibe = pd.read_csv(datos / "consolidado" / "pib_zona_euro.csv")
    pibe["Fecha"] = pd.to_datetime(pibe["Fecha"], format="%d/%m/%y", errors="coerce")

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.ylim(-2, 3)

    barras = ax.bar(pibe.index, pibe["PIB"], color="#708090")
    ax.axhline(y=0, alpha=0.5, color="black", linewidth=0.8)
    ticks_anuales_indexados(ax, pibe["Fecha"])
    ax.text(.98, .02, "IV Trim.", transform=ax.transAxes, ha="right")
    marcar_barras_recortadas(ax, barras, decimales=1)

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g006_pib_zona_euro": plt.gcf()}
