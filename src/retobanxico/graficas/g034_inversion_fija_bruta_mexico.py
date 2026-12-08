"""Gráfica 034: inversion fija bruta mexico.

Cuaderno consolidado de 2024, celda 77 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    df = pd.read_csv(
        datos / "consolidado" / "indicador_de_inversion.csv", encoding="ISO-8859-1"
    )

    df["Fecha"] = pd.to_datetime(df["Fecha"], format="%d/%m/%Y")

    plt.figure(figsize=(10, 6))
    plt.plot(df["Fecha"], df["Total"], label="Total", color="black", linewidth=3)
    plt.plot(
        df["Fecha"],
        df["Maquinaria y equipo total"],
        label="Maquinaria y equipo total",
        color="red",
        linestyle="--",
    )
    plt.plot(
        df["Fecha"],
        df["Construcción"],
        label="Construcción",
        color="orange",
        marker=".",
    )
    start_date = pd.to_datetime("2017-01-01")
    end_date = pd.to_datetime("2023-11-01")
    plt.gca().set_xlim([start_date, end_date])
    plt.legend(frameon=False)
    x_lim = plt.xlim()
    y_lim = plt.ylim()
    plt.text(
        x_lim[1] - 10,
        y_lim[0] + 0.5,
        "Noviembre",
        horizontalalignment="right",
        verticalalignment="bottom",
    )

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g034_inversion_fija_bruta_mexico": plt.gcf()}
