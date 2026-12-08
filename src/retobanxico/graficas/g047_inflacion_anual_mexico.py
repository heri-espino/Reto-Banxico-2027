"""Gráfica 047: inflacion anual mexico.

Cuaderno consolidado de 2024, celda 103 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    INFA = pd.read_csv(
        datos / "consolidado" / "inflacion_anual_mexico.csv", encoding="ISO-8859-1"
    )

    fechas = pd.date_range(start="2018-01-01", end="2024-02-01", freq="MS")

    INFA["Fecha"] = fechas

    INFA["Fecha"] = pd.to_datetime(INFA["Fecha"], format="%d/%m/%Y")
    INFA.set_index("Fecha", inplace=True)

    INPC = INFA["INPC"]
    SUB = INFA["Subyacente"]
    NOSUB = INFA["NoSubyacente"]
    plt.figure(figsize=(10, 6))
    plt.plot(INPC, label="INPC", markersize=3, color="black", linewidth=3)
    plt.plot(SUB, label="Subyacente", marker=".", color="red")
    plt.plot(NOSUB, label="No subyacente", linestyle="--", color="green", linewidth=2)
    plt.legend(frameon=False)
    plt.gca().set_xlim(INFA.index.min(), INFA.index.max())
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    pd.to_datetime("2020-01-01")
    end_date = pd.to_datetime("2024-02-01")
    plt.text(
        end_date, -2.5, "Marzo", horizontalalignment="right", verticalalignment="bottom"
    )
    return {"g047_inflacion_anual_mexico": plt.gcf()}
