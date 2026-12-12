"""Gráfica 005: nomina no agricola estados unidos.

Cuaderno consolidado de 2024, celda 11 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024

from .ejes import marcar_barras_recortadas, ticks_anuales_indexados


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    basena = pd.read_csv(datos / "consolidado" / "nomina_no_agricola.csv")
    basena["Fecha"] = pd.to_datetime(
        basena["Fecha"], format="%d/%m/%y", errors="coerce"
    )

    _fig, ax = plt.subplots(figsize=(10, 6))

    barras = ax.bar(basena.index, basena["Plazas"], color="black")
    ticks_anuales_indexados(ax, basena["Fecha"])
    ax.set_ylim(-500, 1000)
    ax.axhline(y=0, color="black", linewidth=0.5)
    ax.text(.98, .02, "Enero",
            transform=ax.transAxes, ha="right")
    marcar_barras_recortadas(ax, barras, solo_extremos=True)

    ax.spines["bottom"].set_color("black")
    ax.spines["left"].set_color("black")
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    plt.grid(False)

    datos_2019 = basena[basena["Fecha"].dt.year == 2019]

    promedio_2019 = datos_2019["Plazas"].mean()

    plt.axhline(y=promedio_2019, color="r", linestyle="--", label="Promedio 2019")
    plt.legend(frameon=False)
    return {"g005_nomina_no_agricola_estados_unidos": plt.gcf()}
