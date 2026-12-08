"""Gráfica 032: consumo privado mexico.

Cuaderno consolidado de 2024, celda 73 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    df = pd.read_csv(
        datos / "consolidado" / "indicador_de_consumo.csv", encoding="ISO-8859-1"
    )
    df["Fecha"] = pd.to_datetime(df["Fecha"], format="%d/%m/%Y")

    plt.figure(figsize=(10, 6))
    plt.plot(df["Fecha"], df["Total"], label="Total", color="red", linewidth=3)
    plt.plot(
        df["Fecha"],
        df["Bienes totales 2/"],
        label="Bienes totales 1/",
        color="blue",
        linestyle="--",
    )
    plt.plot(
        df["Fecha"],
        df["Servicios nacionales"],
        label="Servicios nacionales",
        color="green",
        marker=".",
    )
    start_date = pd.to_datetime("2017-01-01")
    end_date = pd.to_datetime("2023-11-01")
    plt.gca().set_xlim([start_date, end_date])
    plt.legend(frameon=False)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    x_lim = plt.xlim()
    y_lim = plt.ylim()
    plt.text(
        x_lim[1] - 10,
        y_lim[0] + 0.5,
        "Noviembre",
        horizontalalignment="right",
        verticalalignment="bottom",
    )
    return {"g032_consumo_privado_mexico": plt.gcf()}
