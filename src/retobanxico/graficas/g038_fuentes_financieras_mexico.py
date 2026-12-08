"""Gráfica 038: fuentes financieras mexico.

Cuaderno consolidado de 2024, celda 86 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    fuentes = pd.read_csv(datos / "consolidado" / "fuentes_financieras.csv")

    _fig, ax = plt.subplots(figsize=(10, 6))

    internas = list(fuentes["Internas"].values)
    externas = list(fuentes["Externas"].values)

    x = [str(i) for i in range(0, 11)]

    internas_pos = np.maximum(0, internas)
    internas_neg = np.minimum(0, internas)

    externas_pos = np.maximum(0, externas)
    externas_neg = np.minimum(0, externas)

    plt.axhline(y=0, alpha=0.3, color="black")

    plt.ylim(-2, 12)

    plt.bar(x, internas_pos, color="#6cb601", label="Internas")
    plt.bar(x, internas_neg, color="#6cb601")

    plt.bar(x, externas_pos, bottom=internas_pos, color="#317911", label="Externas")
    plt.bar(x, externas_neg, bottom=internas_neg, color="#317911")

    plt.legend(frameon=False)

    plt.text(-0.15, 8.5, "8.1")
    plt.text(1.85, 5.8, "5.4")
    plt.text(2.85, 8, "7.6")
    plt.text(3.85, 8.6, "7.4")
    plt.text(4.85, 6.8, "6.3")
    plt.text(6.85, 7.5, "6.8")
    plt.text(7.85, 8.1, "7.4")
    plt.text(8.85, 8.4, "7.5")
    plt.text(9.85, 8.4, "7.8")

    plt.text(-0.15, 6.7, "3.0")
    plt.text(1.85, 4.8, "1.0")
    plt.text(2.85, 6.7, "0.3")
    plt.text(3.85, -0.5, "-0.8")
    plt.text(4.85, -0.5, "-0.1")
    plt.text(6.85, -0.62, "-0.3")
    plt.text(7.85, -0.63, "-0.3")
    plt.text(8.85, -0.41, "-0.5")
    plt.text(9.85, -0.6, "-0.2")

    plt.text(-0.15, 2.7, "5.1")
    plt.text(1.85, 2, "4.4")
    plt.text(2.85, 3.5, "7.3")
    plt.text(3.85, 4.2, "8.2")
    plt.text(4.85, 3, "6.4")
    plt.text(6.85, 3.7, "7.1")
    plt.text(7.85, 3.9, "7.7")
    plt.text(8.85, 4, "8.0")
    plt.text(9.85, 4.1, "8.0")

    plt.text(9.3, 9.8, "♦", fontsize=18)
    plt.text(9.8, 9.95, "Total")

    plt.text(-0.15, 7.85, " ♦", color="black", fontsize=18)
    plt.text(1.85, 5.15, " ♦", color="black", fontsize=18)
    plt.text(2.85, 7.35, " ♦", color="black", fontsize=18)
    plt.text(3.85, 7.95, " ♦", color="black", fontsize=18)
    plt.text(4.85, 6.15, " ♦", color="black", fontsize=18)
    plt.text(6.85, 6.85, " ♦", color="black", fontsize=18)
    plt.text(7.85, 7.45, " ♦", color="black", fontsize=18)
    plt.text(8.85, 7.75, " ♦", color="black", fontsize=18)
    plt.text(9.85, 7.75, " ♦", color="black", fontsize=18)

    ax.set_xticks([])
    ax.set_xticklabels([])

    plt.text(-0.3, -1.7, "Prom.")

    plt.text(
        -0.6,
        -2.2,
        "  |                          |                           |                          |                          |                          |                          |                            |                          |                          |                          |                          |",
        fontsize=7,
    )
    plt.text(-0.3, -3.2, "2010-\n2018")
    plt.text(
        1.825,
        -2.8,
        "2019           2020           2021           2022                               2023           2023           2023           2023",
    )
    plt.text(
        1.95,
        -3.2,
        "T4              T4              T4               T4                                   T1              T2               T3              T4",
    )

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g038_fuentes_financieras_mexico": plt.gcf()}
