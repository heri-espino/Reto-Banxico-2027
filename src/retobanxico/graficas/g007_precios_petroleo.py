"""Gráfica 007: precios petroleo.

Cuaderno consolidado de 2024, celda 16 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    WTI = pd.read_csv(datos / "consolidado" / "wti.csv")
    WTI["Fecha"] = pd.to_datetime(WTI["Fecha"], format="%d/%m/%y", errors="coerce")
    WTI.set_index("Fecha", inplace=True)

    Brent = pd.read_csv(datos / "consolidado" / "brent.csv")
    Brent["Fecha"] = pd.to_datetime(Brent["Fecha"], format="%d/%m/%y", errors="coerce")
    Brent.set_index("Fecha", inplace=True)

    Mezcla = pd.read_csv(datos / "consolidado" / "mezcla_mexicana.csv")
    Mezcla["Fecha"] = pd.to_datetime(
        Mezcla["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    Mezcla.set_index("Fecha", inplace=True)

    Y = pd.merge(WTI, Brent, how="inner", left_index=True, right_index=True)
    W = pd.merge(Y, Mezcla, how="inner", left_index=True, right_index=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(W.index, W["WTI"], color="#9ACD32", label="WTI")
    plt.plot(W.index, W["Brent"], color="#FF6347", label="Brent")
    plt.plot(W.index, W["Mezcla"], color="#17becf", label="Mezcla mexicana")

    plt.xlim([pd.Timestamp("2021-01-01"), W.index[-1]])

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    ax.xaxis.set_major_locator(mdates.YearLocator())

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.text(19720, 44, "Marzo")

    plt.legend(frameon=False, loc="upper left")
    return {"g007_precios_petroleo": plt.gcf()}
