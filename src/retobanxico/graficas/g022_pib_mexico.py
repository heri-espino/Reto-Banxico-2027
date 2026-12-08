"""Gráfica 022: pib mexico.

Cuaderno consolidado de 2024, celda 53 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    pibm = pd.read_csv(datos / "consolidado" / "pib_mexico.csv")
    pibm["Period"] = pd.to_datetime(pibm["Period"], format="%d/%m/%y", errors="coerce")
    pibm.set_index("Period", inplace=True)

    _fig, ax1 = plt.subplots(figsize=(10, 6))

    pibm_reset = pibm.reset_index()

    bar_plot = ax1.bar(
        pibm_reset.index,
        pibm_reset["VariacionTrimestral"],
        label="Variaciones trimestrales",
        color="#228B22",
    )
    ax1.tick_params(axis="y")
    ax1.set_ylim(-6, 4)

    ax2 = ax1.twinx()
    line_plot = ax2.plot(
        pibm_reset.index, pibm_reset["Indice"], color="red", label="Índice"
    )
    ax2.tick_params(axis="y")
    ax2.set_ylim(76, 116)

    plt.axhline(y=100, alpha=0.5, color="black", linewidth=0.6)

    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)

    handles, labels = [], []
    handles.append(bar_plot[0])  # Primer elemento de las barras
    labels.append("Variaciones trimestrales")
    handles.append(line_plot[0])  # Primer elemento de la línea
    labels.append("Índice")

    ax1.set_xticks([])
    ax1.set_xticklabels([])

    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)

    # plt.text(-0.5,74.5,"╵         ╵         ╵         ╵         ╵         ╵         ╵         ╵         ╵         ╵")
    # plt.text(-2,72,"2014   2015   2016   2017   2018   2019   2020   2021   2022   2023")

    plt.text(25.4, 115, "│", rotation=60, color="black", fontsize=10, weight="bold")
    plt.text(25.4, 114.5, "│", rotation=60, color="black", fontsize=10, weight="bold")

    plt.text(26.44, 114.37, "│", rotation=60, color="black", fontsize=10, weight="bold")
    plt.text(26.44, 113.9, "│", rotation=60, color="black", fontsize=10, weight="bold")

    plt.text(24.3, 78, "│", rotation=60, color="black", fontsize=10, weight="bold")
    plt.text(24.3, 77.6, "│", rotation=60, color="black", fontsize=10, weight="bold")

    plt.text(23.5, 114.5, "15.4", fontsize=10, color="black")
    plt.text(27.5, 114.5, "4.3", fontsize=10, color="black")
    plt.text(22, 78, "-19.0", fontsize=10, color="black")
    plt.text(38, 78, " →", color="red", fontsize=30)

    x = [
        "I",
        "II",
        "III\n2014     ",
        "IV",
        "I",
        "II",
        "III\n2015     ",
        "IV",
        "I",
        "II",
        "III\n2016     ",
        "IV",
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
    plt.xticks(np.arange(len(x)), x)

    plt.legend(handles, labels, loc="upper left", frameon=False)
    return {"g022_pib_mexico": plt.gcf()}
