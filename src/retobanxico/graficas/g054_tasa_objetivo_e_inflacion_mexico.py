"""Gráfica 054: tasa objetivo e inflacion mexico.

Cuaderno consolidado de 2024, celda 113 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    T1 = pd.read_csv(datos / "consolidado" / "tasa_objetivo.csv", encoding="ISO-8859-1")

    T1["Fechas"] = pd.to_datetime(T1["Fechas"], format="%d/%m/%y")
    T1.set_index("Fechas", inplace=True)
    T1 = T1.resample("ME").last()

    T2 = pd.read_csv(datos / "consolidado" / "inflacion_mensual_interanual_comp.csv")
    T2["Fecha"] = pd.to_datetime(T2["Fecha"], format="%d/%m/%Y")
    T2["Fecha"] = T2["Fecha"] + pd.offsets.MonthEnd(0)
    T2.set_index("Fecha", inplace=True)

    T = T1.join(T2, how="inner")
    plt.figure()
    plt.plot(T["Tasa"], label="Tasa Objetivo 1/", color="darkblue", linestyle="--")
    plt.plot(T["Inflacion I"], label="Inflación", color="red")
    start_date = pd.to_datetime("2016-02-01")
    end_date = pd.to_datetime("2024-03-30")
    plt.text(
        T.index[-1],
        1.84,
        "Febrero",
        horizontalalignment="right",
        verticalalignment="bottom",
    )
    plt.gca().set_xlim([start_date, end_date])
    plt.legend(frameon=False)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g054_tasa_objetivo_e_inflacion_mexico": plt.gcf()}
