"""Gráfica 004: produccion industrial estados unidos.

Cuaderno consolidado de 2024, celda 9 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    pindus = pd.read_csv(datos / "consolidado" / "produccion_industrial.csv")
    pindus["Periodo"] = pd.to_datetime(
        pindus["Periodo"], format="%d/%m/%y", errors="coerce"
    )
    pindus.set_index("Periodo", inplace=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(pindus.index, pindus["Total"], label="Total")
    plt.plot(
        pindus.index,
        pindus["Manufacturas"],
        label="Manufacturas",
        linestyle=":",
        linewidth=2.5,
    )
    plt.plot(pindus.index, pindus["Mineria"], label="Minería", marker="o", markersize=4)
    plt.plot(
        pindus.index,
        pindus["Electricidadgas"],
        label="Electricidad y Gas",
        linestyle="--",
    )
    plt.axhline(y=100, alpha=0.5, color="black")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%Y"))
    plt.text(19720, 76.5, "Enero", ha="right", va="bottom")

    plt.xlim([pd.Timestamp("2019-01-01"), pindus.index[-1]])

    plt.tight_layout()

    plt.legend(
        ["Total", "Manufacturas", "Minería", "Electricidad y Gas"],
        loc="lower left",
        frameon=False,
    )
    return {"g004_produccion_industrial_estados_unidos": plt.gcf()}
