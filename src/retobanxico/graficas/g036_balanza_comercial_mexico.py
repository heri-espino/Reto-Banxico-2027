"""Gráfica 036: balanza comercial mexico.

Cuaderno consolidado de 2024, celda 81 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    BA = pd.read_csv(datos / "consolidado" / "balanza_comercial.csv")

    x = [str(i) for i in range(0, 28)]
    plt.figure(figsize=(10, 6))
    plt.axhline(0, color="black", linewidth=0.6)
    plt.bar(x, BA["Total"], label="Total", color="#696969", alpha=0.5, width=0.6)
    plt.plot(x, BA["Petrolera"], label="Petrolera", color="black", linewidth=3)
    plt.plot(x, BA["No Petrolera"], label="No Petrolera", color="green")

    x = [
        "I",
        "II",
        "III\n2017     ",
        "IV",
        "I",
        "II",
        "III\n2018     ",
        "IV",
        "I",
        "II",
        "III\n2019     ",
        "IV",
        "I",
        "II",
        "III\n2020     ",
        "IV",
        "I",
        "II",
        "III\n2021     ",
        "IV",
        "I",
        "II",
        "III\n2022     ",
        "IV",
        "I",
        "II",
        "III\n2023     ",
        "IV",
    ]
    plt.xticks(np.arange(len(x)), x)
    plt.legend(frameon=False)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g036_balanza_comercial_mexico": plt.gcf()}
