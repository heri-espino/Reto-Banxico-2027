"""Gráfica 006: pib zona euro.

Cuaderno consolidado de 2024, celda 13 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    pibe = pd.read_csv(datos / "consolidado" / "pib_zona_euro.csv")
    pibe["Fecha"] = pd.to_datetime(pibe["Fecha"], format="%d/%m/%y", errors="coerce")

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.ylim(-2, 3)

    plt.bar(pibe.index, pibe["PIB"], color="#708090")

    plt.axhline(y=0, alpha=0.5, color="black", linewidth=0.8)

    plt.text(29.3, -1.95, "IV Trim")

    ax.set_xticks([])
    ax.set_xticklabels([])

    plt.text(
        -0.5,
        -2.15,
        "|                  |                  |                  |                  |                  |                  |                  |                  |",
    )
    plt.text(
        -1.2,
        -2.3,
        "2016            2017            2018            2019            2020            2021            2022            2023            2024",
    )

    plt.text(
        17.35, 2.6, "│", rotation=60, color="red", fontsize=13, weight="extra bold"
    )
    plt.text(
        17.35, 2.55, "│", rotation=60, color="white", fontsize=13, weight="extra bold"
    )
    plt.text(
        17.35, 2.5, "│", rotation=60, color="red", fontsize=13, weight="extra bold"
    )

    plt.text(
        16.4, -1.7, "│", rotation=60, color="red", fontsize=13, weight="extra bold"
    )
    plt.text(
        16.4, -1.75, "│", rotation=60, color="white", fontsize=13, weight="extra bold"
    )
    plt.text(
        16.4, -1.8, "│", rotation=60, color="red", fontsize=13, weight="extra bold"
    )

    plt.text(
        15.35, -1.4, "│", rotation=60, color="red", fontsize=13, weight="extra bold"
    )
    plt.text(
        15.35, -1.45, "│", rotation=60, color="white", fontsize=13, weight="extra bold"
    )
    plt.text(
        15.35, -1.5, "│", rotation=60, color="red", fontsize=13, weight="extra bold"
    )

    plt.text(15.5, 2.6, "12.0")
    plt.text(13.8, -1.4, "-3.4")
    plt.text(17.8, -1.8, "-11.3")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g006_pib_zona_euro": plt.gcf()}
