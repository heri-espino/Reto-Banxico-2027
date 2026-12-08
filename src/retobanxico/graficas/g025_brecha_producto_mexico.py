"""Gráfica 025: brecha producto mexico.

Cuaderno consolidado de 2024, celda 59 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024
from retobanxico.modelos import ajustar_brecha


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    endog = pd.read_csv(datos / "consolidado" / "brecha_producto.csv")
    endog.set_index("Fecha", inplace=True)
    IGAE = endog["IGAE"]

    endog["PIB"] = endog["PIB"].interpolate(method="linear")
    endog = endog.dropna()

    res_ll = ajustar_brecha(endog["PIB"])

    pred = res_ll.get_prediction(start=0, end=len(endog) - 1)
    pred_conf = pred.conf_int()
    pred_conf = pred_conf.iloc[3:]
    PIB = endog.iloc[3:]
    PIB = PIB.reset_index()["PIB"]
    IGAEM = IGAE.iloc[3:]
    IGAEM = IGAEM.dropna()
    IGAEM = IGAEM.reset_index()["IGAE"]
    [i for i in range(len(PIB))]
    plt.figure(figsize=(10, 6))
    plt.plot(PIB, label="PIB", color="red")
    plt.plot(IGAEM, label="IGAE", color="black")
    plt.fill_between(
        PIB.index,
        pred_conf["lower PIB"],
        pred_conf["upper PIB"],
        color="blue",
        alpha=0.2,
        edgecolor=None,
        label="Intervalo al 95% de confianza",
    )
    plt.axhline(y=0, color="black", linewidth=0.5)
    plt.legend(frameon=False, loc="lower left")
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.gca().xaxis.set_ticks([])

    plt.text(
        -0.4,
        -23.6,
        "╵                        ╵                        ╵                        ╵                        ╵                        ╵                        ╵",
        fontfamily="DejaVu Sans",
    )
    plt.text(
        -2.25,
        -24.2,
        "2017                  2018                  2019                  2020                  2021                  2022                  2023",
    )

    plt.xlim(xmin=0, xmax=80)
    plt.ylim(ymax=6)

    plt.text(72.5, -22.5, "Diciembre")
    return {"g025_brecha_producto_mexico": plt.gcf()}
