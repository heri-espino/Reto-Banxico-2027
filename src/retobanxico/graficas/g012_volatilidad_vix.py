"""Gráfica 012: volatilidad vix.

Cuaderno consolidado de 2024, celda 26 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    VIX = pd.read_csv(datos / "consolidado" / "vix.csv")
    VIX["Fecha"] = pd.to_datetime(VIX["Fecha"], format="%d/%m/%y", errors="coerce")
    VIX.set_index("Fecha", inplace=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(VIX.index, VIX["VIX"], color="green")

    plt.xlim([pd.Timestamp("2021-01-01"), VIX.index[-1]])
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.text(19722, 11.3, "Marzo")
    return {"g012_volatilidad_vix": plt.gcf()}
