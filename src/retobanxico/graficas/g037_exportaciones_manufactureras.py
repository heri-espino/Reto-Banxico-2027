"""Gráfica 037: exportaciones manufactureras.

Cuaderno consolidado de 2024, celda 83 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    df = pd.read_csv(datos / "consolidado" / "exportaciones_manufactureras.csv")
    df["Fecha"] = pd.to_datetime(df["Fecha"], format="%d/%m/%Y")
    df.set_index("Fecha", inplace=True)

    total = df["Total"]
    auto = df["Automotriz"]
    no_auto = df["No automotriz"]
    [i for i in range(len(total))]

    plt.figure(figsize=(10, 6))
    plt.plot(total, label="Total", linewidth=3, color="black")
    plt.plot(auto, label="Automotriz", color="green", linestyle="--")
    plt.plot(no_auto, label="No Automotriz", color="red", marker=".")
    start_date = pd.to_datetime("2017-01-01")
    end_date = pd.to_datetime("2024-01-01")
    plt.gca().set_xlim([start_date, end_date])

    plt.text(
        end_date, 29, "Enero", horizontalalignment="right", verticalalignment="bottom"
    )

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    plt.legend(frameon=False, fontsize=9)

    return {"g037_exportaciones_manufactureras": plt.gcf()}
