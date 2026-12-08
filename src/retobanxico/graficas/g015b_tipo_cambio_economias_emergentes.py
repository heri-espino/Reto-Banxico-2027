"""Gráfica 015b: tipo cambio economias emergentes.

Cuaderno consolidado de 2024, celda 36 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    cav = pd.read_csv(datos / "consolidado" / "tipo_cambio_emergentes.csv")
    dxy = pd.read_csv(datos / "consolidado" / "dxy.csv")

    A = pd.merge(cav, dxy, on="Fecha", how="inner")

    _fig, ax = plt.subplots(figsize=(10, 6))

    A["Fecha"] = pd.to_datetime(A["Fecha"], format="%d/%m/%y", errors="coerce")
    A.set_index("Fecha", inplace=True)

    plt.plot(A.index, A["COP"], color="#FF4500", label="COP")
    plt.plot(A.index, A["CNY"], color="#9ACD32", label="CNY")
    plt.plot(A.index, A["BRL"], color="#17becf", label="BRL")
    plt.plot(A.index, A["INR"], color="#FFD700", label="INR")
    plt.plot(A.index, A["IDR"], color="#C71585", label="IDR")
    plt.plot(A.index, A["DXY"], color="#4682B4", label="DXY 1/")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2019-01-01"), A.index[-1]])

    plt.text(19690, 89.5, "Marzo")

    plt.legend(frameon=False, loc="upper left")
    return {"g015b_tipo_cambio_economias_emergentes": plt.gcf()}
