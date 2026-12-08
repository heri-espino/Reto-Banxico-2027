"""Gráfica 002: pronosticos crecimiento weo.

Cuaderno consolidado de 2024, celda 5 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    WEO = pd.read_csv(datos / "consolidado" / "pronosticos_weo.csv")

    JUN = WEO["Mundial"]
    ULT = WEO["Avanzadas"]
    OBJ = WEO["Emergentes"]
    x = WEO["Periodo"].copy()

    x[1] = (
        "WEO de Octubre 2023\n                                          Pronóstico 2024"
    )
    x[3] = (
        "WEO de Octubre 2023\n                                          Pronóstico 2025"
    )

    bar_width = 0.15

    r1 = np.arange(len(x))
    r2 = [x + bar_width for x in r1]
    r3 = [x + bar_width for x in r2]

    plt.figure(figsize=(10, 8))

    bars1 = plt.bar(
        r1, JUN, color="#6495ED", width=bar_width, edgecolor="white", label="Mundial"
    )
    bars2 = plt.bar(
        r2, ULT, color="#006400", width=bar_width, edgecolor="white", label="Avanzadas"
    )
    bars3 = plt.bar(
        r3, OBJ, color="#DC143C", width=bar_width, edgecolor="white", label="Emergentes"
    )

    for bars in [bars1, bars2, bars3]:
        for bar in bars:
            height = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width() / 2.0,
                height,
                f"{height:.1f}",
                ha="center",
                va="bottom",
            )

    plt.ylim(ymax=5)
    plt.xticks([r + bar_width for r in range(len(x))], x)
    plt.axhline(0, linestyle="solid", alpha=0.5, color="black")
    plt.legend(frameon=False)

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.xlabel(" ")
    return {"g002_pronosticos_crecimiento_weo": plt.gcf()}
