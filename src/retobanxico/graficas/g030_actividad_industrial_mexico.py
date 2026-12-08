"""Gráfica 030: actividad industrial mexico.

Cuaderno consolidado de 2024, celda 69 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    aindus = pd.read_csv(datos / "consolidado" / "actividad_industrial.csv")
    _fig, ax = plt.subplots(figsize=(10, 6))

    aindus["Fecha"] = pd.to_datetime(
        aindus["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    aindus.set_index("Fecha", inplace=True)

    plt.plot(
        aindus.index,
        aindus["Mineria"],
        label="Minería",
        color="#6B8E23",
        linestyle=":",
        linewidth=2.5,
    )
    plt.plot(
        aindus.index,
        aindus["Electricidad"],
        label="Energía, agua y gas",
        color="#8B0000",
        linestyle="--",
    )
    plt.plot(
        aindus.index,
        aindus["Construccion"],
        label="Construcción",
        color="#2F4F4F",
        marker="o",
        markersize=3,
    )
    plt.plot(
        aindus.index, aindus["Manufacturas"], label="Manufacturas", color="#6A5ACD"
    )

    plt.text(19480, 54.5, "Diciembre")

    plt.xlim([pd.Timestamp("2017-01-01"), aindus.index[-1]])

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.legend(frameon=False, loc="lower left")
    return {"g030_actividad_industrial_mexico": plt.gcf()}
