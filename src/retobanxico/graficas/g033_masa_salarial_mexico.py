"""Gráfica 033: masa salarial mexico.

Cuaderno consolidado de 2024, celda 75 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    masa = pd.read_csv(datos / "consolidado" / "masa_salarial.csv")

    _fig, ax = plt.subplots(figsize=(10, 6))

    masa["Fecha"] = pd.to_datetime(masa["Fecha"], format="%d/%m/%y", errors="coerce")
    masa.set_index("Fecha", inplace=True)

    plt.plot(
        masa.index,
        masa["Ocupada"],
        color="blue",
        label="Población ocupada remunerada",
        marker="o",
        markersize=4,
    )
    plt.plot(
        masa.index,
        masa["Ingreso"],
        color="red",
        label="Ingreso promedio real",
        linestyle="--",
    )
    plt.plot(masa.index, masa["Masa"], color="green", label="Masa salarial real")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2017-01-01"), masa.index[-1]])

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    plt.text(19560, 81, "IV Trim")

    plt.legend(frameon=False, loc="upper left")
    return {"g033_masa_salarial_mexico": plt.gcf()}
