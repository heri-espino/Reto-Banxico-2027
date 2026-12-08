"""Gráfica 051: inflacion no subyacente mexico.

Cuaderno consolidado de 2024, celda 103 (segundo panel).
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

    INFA["INPC"]
    INFA["Subyacente"]
    NOSUB = INFA["NoSubyacente"]

    AGR = INFA["Agropecuarios"]
    EN = INFA["Energéticos"]
    plt.figure(figsize=(10, 6))
    plt.plot(
        AGR, label="Agropecuarios", color="midnightblue", linestyle="--", linewidth=2
    )
    plt.plot(
        EN,
        label="Energéticos y tarifas autorizadas por el gobierno",
        color="darkred",
        marker=".",
        linewidth=2,
    )
    plt.plot(NOSUB, label="No subyacente", color="green", linewidth=3)
    pd.to_datetime("2020-01-01")
    end_date = pd.to_datetime("2024-02-02")
    plt.text(
        end_date,
        -10.45,
        "Marzo",
        horizontalalignment="right",
        verticalalignment="bottom",
    )
    plt.legend(frameon=False, loc="upper left", fontsize=9.9)
    plt.gca().set_xlim(INFA.index.min(), INFA.index.max())
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g051_inflacion_no_subyacente_mexico": plt.gcf()}
