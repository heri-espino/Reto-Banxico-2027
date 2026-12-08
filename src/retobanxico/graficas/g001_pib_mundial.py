"""Gráfica 001: pib mundial.

Cuaderno consolidado de 2024, celda 3 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    PIB = pd.read_csv(
        datos / "consolidado" / "crecimiento_pib_real.csv", encoding="ISO-8859-1"
    )
    Media = np.mean(PIB["Mundial"])

    antes_2024 = PIB[PIB["Año"] <= 2024]
    desde_2024 = PIB[PIB["Año"] >= 2024]
    plt.figure(figsize=(10, 6))

    plt.plot(
        antes_2024["Año"],
        antes_2024["Mundial"],
        label="Mundial",
        color="blue",
        linewidth=3,
    )
    plt.plot(
        antes_2024["Año"],
        antes_2024["Avanzadas"],
        label="Economías avanzadas",
        color="green",
    )
    plt.plot(
        antes_2024["Año"],
        antes_2024["Emergentes"],
        label="Economías emergentes",
        color="red",
    )

    plt.plot(antes_2024["Año"], antes_2024["China"], label="China", color="purple")
    plt.plot(antes_2024["Año"], antes_2024["EUA"], label="EUA", color="orange")

    plt.plot(
        desde_2024["Año"],
        desde_2024["Mundial"],
        linestyle="--",
        color="blue",
        linewidth=3,
    )
    plt.plot(desde_2024["Año"], desde_2024["Avanzadas"], linestyle="--", color="green")
    plt.plot(desde_2024["Año"], desde_2024["Emergentes"], linestyle="--", color="red")

    plt.plot(desde_2024["Año"], desde_2024["China"], linestyle="--", color="purple")
    plt.plot(desde_2024["Año"], desde_2024["EUA"], linestyle="--", color="orange")

    plt.axhline(Media, color="blue", linestyle=":", label="Media mundial")
    plt.axhline(0, color="black", alpha=0.9, linewidth=0.7)
    plt.xlim(xmin=2016, xmax=2028)

    plt.legend(frameon=False)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g001_pib_mundial": plt.gcf()}
