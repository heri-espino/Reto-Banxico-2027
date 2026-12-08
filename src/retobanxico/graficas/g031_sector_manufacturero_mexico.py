"""Gráfica 031: sector manufacturero mexico.

Cuaderno consolidado de 2024, celda 71 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    manuf = pd.read_csv(datos / "consolidado" / "sector_manufacturero.csv")
    _fig, ax = plt.subplots(figsize=(10, 6))

    manuf["Fecha"] = pd.to_datetime(manuf["Fecha"], format="%d/%m/%y", errors="coerce")
    manuf.set_index("Fecha", inplace=True)

    plt.plot(
        manuf.index,
        manuf["Equipo"],
        label="Manufacturas de equipo de transporte",
        color="#4169E1",
        marker="o",
        markersize=3,
    )
    plt.plot(
        manuf.index,
        manuf["Nequipo"],
        label="Manufacturas sin equipo de transporte 2/",
        color="#8B0000",
    )

    plt.xlim([pd.Timestamp("2017-01-01"), manuf.index[-1]])

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.legend(frameon=False, loc="upper left")
    plt.ylim(60, 115)

    plt.text(18365, 63, "│", rotation=60, color="black", fontsize=10, weight="bold")
    plt.text(18365, 62.5, "│", rotation=60, color="black", fontsize=10, weight="bold")

    plt.text(18295, 64, "│", rotation=60, color="black", fontsize=10, weight="bold")
    plt.text(18295, 63.5, "│", rotation=60, color="black", fontsize=10, weight="bold")

    plt.text(18450, 62, "15.7", color="#4169E1")

    plt.text(19480, 61, "Diciembre")
    return {"g031_sector_manufacturero_mexico": plt.gcf()}
