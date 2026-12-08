"""Gráfica 005: nomina no agricola estados unidos.

Cuaderno consolidado de 2024, celda 11 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    basena = pd.read_csv(datos / "consolidado" / "nomina_no_agricola.csv")
    basena["Fecha"] = pd.to_datetime(
        basena["Fecha"], format="%d/%m/%y", errors="coerce"
    )

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.bar(basena.index, basena["Plazas"], color="black")
    plt.xlim(-1.5)

    plt.text(
        -1.7206,
        -533,
        "    |                          |                          |                          |                          |                          |                          |",
    )
    plt.text(
        -4,
        -610,
        "     2018                   2019                   2020                   2021                   2022                   2023                   2024",
    )
    plt.text(68, -480, "Enero")
    plt.xticks([])
    plt.axhline(y=0, color="black", linewidth=0.5)

    plt.plot([27, 35], [930, 870], color="white", linewidth=1.5)
    plt.plot([27.6, 32.5], [950, 915], color="red", linewidth=1.5)
    plt.plot([27.6, 32.5], [900, 860.5], color="red", linewidth=1.5)
    plt.text(22, 900, "4,565")

    plt.plot([25.6, 27.5], [-410, -425], color="white", linewidth=1.5)
    plt.plot([25.6, 27.5], [-385, -400], color="red", linewidth=1.5)
    plt.plot([25.6, 27.5], [-435, -450], color="red", linewidth=1.5)
    plt.text(18.5, -430, "-20,514")

    plt.ylim(-500, 1000)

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
