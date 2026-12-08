"""Gráfica 040: indices bursatiles mexico.

Cuaderno consolidado de 2024, celda 90 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    indicesmex = pd.read_csv(
        datos / "consolidado" / "indices_mexico.csv", low_memory=False
    )
    _fig, ax = plt.subplots(figsize=(10, 6))

    indicesmex["Fecha"] = pd.to_datetime(
        indicesmex["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    indicesmex = indicesmex.dropna(subset=["Fecha"])
    indicesmex.set_index("Fecha", inplace=True)

    plt.plot(indicesmex.index, indicesmex["IPC"], color="#3CB371", label="S&P/BMV IPC")
    plt.plot(
        indicesmex.index, indicesmex["INMEX"], color="#FF6347", label="S&P/BMV INMEX 1/"
    )

    plt.xlim([pd.Timestamp("2019-01-01"), indicesmex.index[-1]])

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    plt.text(19680, 72.5, "Marzo")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.legend(frameon=False, loc="upper left")
    return {"g040_indices_bursatiles_mexico": plt.gcf()}
