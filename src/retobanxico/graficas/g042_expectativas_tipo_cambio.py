"""Gráfica 042: expectativas tipo cambio.

Cuaderno consolidado de 2024, celda 94 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    FX = pd.read_csv(
        datos / "consolidado" / "expectativas_tipo_de_cambio.csv", encoding="ISO-8859-1"
    )
    data = {
        "Fecha": [
            "02/2023",
            "03/2023",
            "04/2023",
            "05/2023",
            "06/2023",
            "07/2023",
            "08/2023",
            "09/2023",
            "10/2023",
            "11/2023",
            "12/2023",
            "01/2024",
            "02/2024",
        ]
    }

    FX["Fecha"] = data["Fecha"]

    x = FX["Fecha"]

    bar_width = 0.35

    r1 = np.arange(len(x))
    r2 = [x + bar_width for x in r1]
    plt.figure(figsize=(11, 7))

    plt.bar(
        r1,
        FX["Media"],
        color="green",
        width=bar_width,
        edgecolor="white",
        label="Media",
        hatch="/",
    )
    plt.bar(
        r2,
        FX["Mediana"],
        color="orange",
        width=bar_width,
        edgecolor="white",
        label="Mediana",
    )
    plt.legend(frameon=False)
    plt.ylim(ymin=16.5, ymax=19)
    plt.xticks([r + bar_width / 2 for r in range(len(x))], x, rotation=90)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g042_expectativas_tipo_cambio": plt.gcf()}
