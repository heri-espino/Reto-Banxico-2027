"""Gráfica 008: precios maiz trigo.

Cuaderno consolidado de 2024, celda 18 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    maiz = pd.read_csv(datos / "consolidado" / "maiz.csv")
    maiz["Fecha"] = pd.to_datetime(maiz["Fecha"], format="%d/%m/%y", errors="coerce")
    maiz.set_index("Fecha", inplace=True)

    trigo = pd.read_csv(datos / "consolidado" / "trigo.csv")
    trigo["Fecha"] = pd.to_datetime(trigo["Fecha"], format="%d/%m/%y", errors="coerce")
    trigo.set_index("Fecha", inplace=True)

    Y = pd.merge(maiz, trigo, how="inner", left_index=True, right_index=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(Y.index, Y["Maiz"], label="Maíz", color="#17becf")
    plt.plot(Y.index, Y["Trigo"], label="Trigo", color="#FF6347")

    plt.xlim([pd.Timestamp("2019-01-01"), Y.index[-1]])

    plt.text(19690, 75, "Marzo")

    date_format = mdates.DateFormatter("%Y")
    ax.xaxis.set_major_formatter(date_format)

    ax.xaxis.set_major_locator(mdates.YearLocator())

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.legend(frameon=False, loc="upper left")
    return {"g008_precios_maiz_trigo": plt.gcf()}
