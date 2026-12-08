"""Gráfica 014: diferenciales curva tesoro estados unidos.

Cuaderno consolidado de 2024, celda 32 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    dif = pd.read_csv(datos / "consolidado" / "diferenciales_bonos_tesoro.csv")
    _fig, ax = plt.subplots(figsize=(10, 6))

    dif["Fecha"] = pd.to_datetime(dif["Fecha"], format="%d/%m/%y", errors="coerce")
    dif.set_index("Fecha", inplace=True)

    plt.plot(
        dif.index,
        dif["30y5"],
        color="#9ACD32",
        label="30 y 5 años",
        marker="o",
        markersize=4,
    )
    plt.plot(
        dif.index, dif["10y2"], color="#FF4500", label="10 y 2 años", linestyle="--"
    )
    plt.plot(dif.index, dif["cp"], color="#17becf", label="Spread de corto plazo 1/")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.text(19680, -2.25, "Marzo")
    plt.text(19655, -2.43, "Febrero", color="#17becf")

    ax.set_ylim(bottom=-2.5)
    plt.axhline(y=0, alpha=0.3, color="black")

    plt.xlim([pd.Timestamp("2019-01-01"), dif.index[-1]])

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    plt.legend(frameon=False, loc="lower left")
    return {"g014_diferenciales_curva_tesoro_estados_unidos": plt.gcf()}
