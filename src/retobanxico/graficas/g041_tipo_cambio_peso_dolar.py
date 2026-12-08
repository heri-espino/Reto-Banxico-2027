"""Gráfica 041: tipo cambio peso dolar.

Cuaderno consolidado de 2024, celda 92 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    DOL = pd.read_csv(datos / "consolidado" / "tipo_cambio_fix.csv")
    DOL["FECHA"] = pd.to_datetime(
        DOL["FECHA"], format="%d/%m/%Y"
    )  # Asegúrate de que la columna de fecha sea de tipo datetime
    DOL["MA100"] = DOL["FIX"].rolling(window=100).mean()
    DOL["MA50"] = DOL["FIX"].rolling(window=50).mean()

    _fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(DOL["FECHA"], DOL["FIX"], label="Tipo de cambio", color="green")
    ax.plot(
        DOL["FECHA"],
        DOL["MA100"],
        label="Media móvil de 100 días",
        linestyle="--",
        color="orange",
    )
    ax.plot(
        DOL["FECHA"],
        DOL["MA50"],
        label="Media móvil de 50 días",
        linestyle="--",
        color="midnightblue",
    )
    start_date = pd.to_datetime("2020-01-01")
    end_date = pd.to_datetime("2024-03-13")
    plt.gca().set_xlim([start_date, end_date])
    ax.text(
        end_date, 16.3, "Marzo", horizontalalignment="right", verticalalignment="bottom"
    )

    ax.xaxis.set_major_locator(
        plt.MaxNLocator(nbins=len(DOL["FECHA"].dt.year.unique()))
    )

    ax.legend(frameon=False)
    ax.set_xlim(
        DOL["FECHA"].iloc[100], DOL["FECHA"].iloc[-1] + pd.DateOffset(days=25)
    )  # Ajustar los límites del eje x

    date_format = mdates.DateFormatter("%Y")
    ax.xaxis.set_major_formatter(date_format)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    DOL = DOL.iloc[1461:]

    min(DOL["FIX"])
    max(DOL["FIX"])
    return {"g041_tipo_cambio_peso_dolar": plt.gcf()}
