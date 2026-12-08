"""Gráfica 035: cuenta corriente mexico.

Cuaderno consolidado de 2024, celda 79 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    PIBC = pd.read_csv(datos / "consolidado" / "cuenta_corriente.csv")
    PIBC = pd.DataFrame(PIBC)
    PIBC

    PIBR = list(PIBC["CC"].values)
    INVR = list(PIBC["MP"].values)
    INVNR = list(PIBC["MNP"].values)
    CONSUMO = list(PIBC["BAP"].values)
    INVENT = list(PIBC["S"].values)
    EXPN = list(PIBC["IP"].values)
    GASTOP = list(PIBC["IS"].values)

    x = [str(i) for i in range(0, 28)]

    y1 = INVR
    y2 = INVNR
    y3 = CONSUMO
    y4 = INVENT
    y5 = EXPN
    y6 = GASTOP

    y1_pos = np.maximum(0, y1)
    y1_neg = np.minimum(0, y1)

    y2_pos = np.maximum(0, y2)
    y2_neg = np.minimum(0, y2)

    y3_pos = np.maximum(0, y3)
    y3_neg = np.minimum(0, y3)

    y4_pos = np.maximum(0, y4)
    y4_neg = np.minimum(0, y4)

    y5_pos = np.maximum(0, y5)
    y5_neg = np.minimum(0, y5)

    y6_pos = np.maximum(0, y6)
    y6_neg = np.minimum(0, y6)

    y = np.array(PIBR)

    ancho_barras = 0.4

    colores_originales = [
        "#1f77b4",
        "#ff7f0e",
        "#2ca02c",
        "#d62728",
        "#9467bd",
        "#8c564b",
        "black",
    ]

    colores = colores_originales

    plt.figure(figsize=(10, 6))
    plt.axhline(0, color="black", linewidth=0.5)
    plt.plot(x, y, color=colores[6], marker="o", markersize=3, label="Cuenta Corriente")

    plt.bar(
        x, y1_pos, color=colores[0], width=ancho_barras, label="Mercancías petroleras"
    )
    plt.bar(x, y1_neg, color=colores[0], width=ancho_barras)
    plt.bar(
        x,
        y2_pos,
        bottom=y1_pos,
        color=colores[1],
        width=ancho_barras,
        label="Mercancías no petroleras",
    )
    plt.bar(x, y2_neg, bottom=y1_neg, color=colores[1], width=ancho_barras)
    plt.bar(
        x,
        y3_pos,
        bottom=y1_pos + y2_pos,
        color=colores[2],
        width=ancho_barras,
        label="Bienes adquiridos en puertos",
    )
    plt.bar(x, y3_neg, bottom=y1_neg + y2_neg, color=colores[2], width=ancho_barras)
    plt.bar(
        x,
        y4_pos,
        bottom=y1_pos + y2_pos + y3_pos,
        color=colores[3],
        width=ancho_barras,
        label="Servicios",
    )
    plt.bar(
        x, y4_neg, bottom=y1_neg + y2_neg + y3_neg, color=colores[3], width=ancho_barras
    )
    plt.bar(
        x,
        y5_pos,
        bottom=y1_pos + y2_pos + y3_pos + y4_pos,
        color=colores[4],
        width=ancho_barras,
        label="Ingreso primario",
    )
    plt.bar(
        x,
        y5_neg,
        bottom=y1_neg + y2_neg + y3_neg + y4_neg,
        color=colores[4],
        width=ancho_barras,
    )
    plt.bar(
        x,
        y6_pos,
        bottom=y1_pos + y2_pos + y3_pos + y4_pos + y5_pos,
        color=colores[5],
        width=ancho_barras,
        label="Ingreso secundario",
    )
    plt.bar(
        x,
        y6_neg,
        bottom=y1_neg + y2_neg + y3_neg + y4_neg + y5_neg,
        color=colores[5],
        width=ancho_barras,
    )

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.xlabel("  ")
    plt.ylabel(" ")
    plt.legend(frameon=False)
    plt.title(" ")

    nuevas_etiquetas = [
        "I",
        "II",
        "III\n2017     ",
        "IV",
        "I",
        "II",
        "III\n2018     ",
        "IV",
        "I",
        "II",
        "III\n2019     ",
        "IV",
        "I",
        "II",
        "III\n2020     ",
        "IV",
        "I",
        "II",
        "III\n2021     ",
        "IV",
        "I",
        "II",
        "III\n2022     ",
        "IV",
        "I",
        "II",
        "III\n2023     ",
        "IV",
    ]
    plt.xticks(np.arange(len(nuevas_etiquetas)), nuevas_etiquetas)
    return {"g035_cuenta_corriente_mexico": plt.gcf()}
