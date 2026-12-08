"""Gráfica 015a: tipo cambio economias avanzadas.

Cuaderno consolidado de 2024, celda 34 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    cav = pd.read_csv(datos / "consolidado" / "tipo_cambio_avanzadas.csv")
    dxy = pd.read_csv(datos / "consolidado" / "dxy.csv")

    A = pd.merge(cav, dxy, on="Fecha", how="inner")

    _fig, ax = plt.subplots(figsize=(10, 6))

    A["Fecha"] = pd.to_datetime(A["Fecha"], format="%d/%m/%y", errors="coerce")
    A.set_index("Fecha", inplace=True)

    plt.plot(A.index, A["EUR"], color="#FF4500", label="EUR")
    plt.plot(A.index, A["JPY"], color="#9ACD32", label="JPY")
    plt.plot(A.index, A["GBP"], color="#17becf", label="GBP")
    plt.plot(A.index, A["CAD"], color="#FFD700", label="CAD")
    plt.plot(A.index, A["KRW"], color="#C71585", label="KRW")
    plt.plot(A.index, A["AUD"], color="#BC8F8F", label="AUD")
    plt.plot(A.index, A["DXY"], color="#4682B4", label="DXY 1/")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2019-01-01"), A.index[-1]])

    plt.text(19690, 86.5, "Marzo")

    plt.legend(frameon=False, loc="upper left")
    return {"g015a_tipo_cambio_economias_avanzadas": plt.gcf()}
