"""Gráfica 018: inflacion economias emergentes.

Cuaderno consolidado de 2024, celda 43 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    EMERG = pd.read_csv(
        datos / "consolidado" / "inflacion_economias_emergentes.csv",
        encoding="ISO-8859-1",
    )

    JUN = EMERG["JUNIO"]
    ULT = EMERG["ULTIMODATO"]
    OBJ = EMERG["OBJETIVO"]
    x = EMERG["Pais"]

    bar_width = 0.35

    r1 = np.arange(len(x))
    r2 = [x + bar_width for x in r1]
    plt.figure(figsize=(10, 9))

    plt.bar(
        r1,
        JUN,
        color="midnightblue",
        width=bar_width,
        edgecolor="white",
        alpha=0.3,
        label="Septiembre de 2023",
    )
    plt.bar(
        r2,
        ULT,
        color="darkgreen",
        width=bar_width,
        edgecolor="white",
        alpha=0.7,
        label="Último dato disponible",
    )
    plt.scatter(x, OBJ, color="black", marker="p", label="Objetivo de inflación")
    # Configurar las etiquetas del eje x y añadir leyenda
    plt.xlabel("Países", fontweight="bold", fontsize=15)
    plt.xticks([r + bar_width / 2 for r in range(len(x))], x, rotation=90)
    plt.axhline(0, linestyle="solid", alpha=0.5, color="black")
    plt.legend(frameon=False)

    plt.ylim(-2, 20)

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.xlabel(" ")
    return {"g018_inflacion_economias_emergentes": plt.gcf()}
