"""Gráfica 010: precios gas natural.

Cuaderno consolidado de 2024, celda 22 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    gasA = pd.read_csv(datos / "consolidado" / "gas_natural_europa.csv")
    gasA["Fecha"] = pd.to_datetime(gasA["Fecha"], format="%d/%m/%y", errors="coerce")
    gasA.set_index("Fecha", inplace=True)

    gasEU = pd.read_csv(datos / "consolidado" / "gas_natural_eua.csv")
    gasEU["Fecha"] = pd.to_datetime(gasEU["Fecha"], format="%d/%m/%y", errors="coerce")
    gasEU.set_index("Fecha", inplace=True)

    Y = pd.merge(gasA, gasEU, how="inner", left_index=True, right_index=True)

    _fig, ax1 = plt.subplots(figsize=(10, 6))

    ax1.plot(Y.index, Y["PrecioEU"], color="#17becf")

    ax2 = ax1.twinx()
    ax2.plot(Y.index, Y["Dutch"], color="gray")

    ax1.tick_params(axis="y")
    ax1.set_ylim(0, 25)
    ax1.xaxis.set_major_locator(mdates.YearLocator())
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax1.spines["right"].set_visible(False)
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)

    plt.text(17950, 310, "—", color="#17becf", fontweight="bold", fontsize=16)
    plt.text(18020, 310, "Estados Unidos 1/")
    plt.text(17950, 290, "—", color="gray", fontweight="bold", fontsize=16)
    plt.text(18020, 290, "Europa 2/")

    plt.xlim([pd.Timestamp("2019-01-01"), Y.index.max()])

    plt.text(19630, -5, "Marzo")

    plt.text(17950, 190, "←", color="#17becf", fontsize=30)
    plt.text(19650, 190, "→", color="gray", fontsize=30)
    return {"g010_precios_gas_natural": plt.gcf()}
