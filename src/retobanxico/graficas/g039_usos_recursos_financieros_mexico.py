"""Gráfica 039: usos recursos financieros mexico.

Cuaderno consolidado de 2024, celda 88 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    fuentes = pd.read_csv(datos / "consolidado" / "usos_fuentes_financieras.csv")

    _fig, ax = plt.subplots(figsize=(10, 6))

    rerserva = list(fuentes["Reserva"].values)
    publico = list(fuentes["Publico"].values)
    privado = list(fuentes["Privado"].values)
    otros = list(fuentes["Otros"].values)

    x = [str(i) for i in range(0, 11)]

    rerserva_pos = np.maximum(0, rerserva)
    rerserva_neg = np.minimum(0, rerserva)

    publico_pos = np.maximum(0, publico)
    publico_neg = np.minimum(0, publico)

    privado_pos = np.maximum(0, privado)
    privado_neg = np.minimum(0, privado)

    otros_pos = np.maximum(0, otros)
    otros_neg = np.minimum(0, otros)

    plt.axhline(y=0, alpha=0.3, color="black")

    plt.ylim(-2, 12)

    plt.bar(x, privado_pos, color="#2F4F4F", label="Fin. al sector privado")
    plt.bar(x, privado_neg, color="#2F4F4F")

    plt.bar(
        x,
        publico_pos,
        bottom=privado_pos,
        color="#008c9e",
        label="Fin. al sector público",
    )
    plt.bar(x, publico_neg, bottom=privado_neg, color="#008c9e")

    plt.bar(
        x,
        rerserva_pos,
        bottom=privado_pos + publico_pos,
        color="#9ce0db",
        label="Reserva internacional",
    )
    plt.bar(x, rerserva_neg, bottom=privado_neg + publico_neg, color="#9ce0db")

    plt.bar(
        x,
        otros_pos,
        bottom=rerserva_pos + publico_pos + privado_pos,
        color="#aaaaaa",
        label="Otros",
    )
    plt.bar(
        x, otros_neg, bottom=rerserva_neg + publico_neg + privado_neg, color="#aaaaaa"
    )

    plt.legend(frameon=False)

    plt.text(-0.15, 7.85, "♦", color="black", fontsize=18)
    plt.text(1.85, 5.15, "♦", color="black", fontsize=18)
    plt.text(2.85, 7.35, "♦", color="black", fontsize=18)
    plt.text(3.85, 7.05, "♦", color="black", fontsize=18)
    plt.text(4.85, 6.95, "♦", color="black", fontsize=18)
    plt.text(6.85, 6.85, "♦", color="black", fontsize=18)
    plt.text(7.85, 7.35, "♦", color="black", fontsize=18)
    plt.text(8.85, 7.55, "♦", color="black", fontsize=18)
    plt.text(9.85, 7.55, "♦", color="black", fontsize=18)

    plt.text(-0.15, 8.5, "8.1")
    plt.text(1.85, 5.8, "5.4")
    plt.text(2.85, 8, "7.6")
    plt.text(3.85, 7.7, "7.4")
    plt.text(4.85, 7.6, "6.3")
    plt.text(6.85, 7.6, "6.8")
    plt.text(7.85, 8.1, "7.4")
    plt.text(8.85, 8.3, "7.5")
    plt.text(9.85, 8.3, "7.8")

    ax.set_xticks([])
    ax.set_xticklabels([])

    plt.text(-0.3, -1.7, "Prom.")

    plt.text(7.9, 11.8, "♦", fontsize=18)
    plt.text(8.4, 11.9, "Total")

    plt.text(
        -0.6,
        -2.11,
        "  ╻                 ╻                     ╻                   ╻                   ╻                   ╻                   ╻                     ╻                   ╻                   ╻                   ╻                   ╻",
        fontsize=7,
        fontfamily="DejaVu Sans",
    )
    plt.text(-0.3, -3.2, "2010-\n2018")
    plt.text(
        1.7,
        -2.8,
        "2019       2020       2021       2022                      2023       2023       2023       2023",
    )
    plt.text(
        1.8,
        -3.2,
        " T4           T4           T4           T4                          T1           T2           T3           T4",
    )

    plt.text(-0.15, 1.5, "3.0", color="white")
    plt.text(1.85, 0.7, "1.7", color="white")
    plt.text(2.85, 0.2, "0.4", color="white")
    plt.text(3.85, 0.5, "1.3", color="white")
    plt.text(4.85, 1.5, "2.9", color="white")
    plt.text(6.85, 1.3, "2.7", color="white")
    plt.text(7.85, 1.2, "2.6", color="white")
    plt.text(8.85, 1.1, "2.5", color="white")
    plt.text(9.85, 1.1, "2.5", color="white")

    plt.text(-0.15, 4.5, "3.3", color="white")
    plt.text(1.85, 2.9, "2.3", color="white")
    plt.text(2.85, 2.6, "4.2", color="white")
    plt.text(3.85, 3.4, "3.8", color="white")
    plt.text(4.85, 4.8, "4.3", color="white")
    plt.text(6.85, 4.8, "4.5", color="white")
    plt.text(7.85, 5, "4.8", color="white")
    plt.text(8.85, 5, "5.0", color="white")
    plt.text(9.85, 4.7, "4.3", color="white")

    plt.text(-0.15, 6.45, "0.7", color="white")
    plt.text(1.85, 4.1, "0.5", color="white")
    plt.text(2.85, 5, "1.3", color="white")
    plt.text(3.85, 5.2, "0.5", color="white")
    plt.text(4.8, -0.4, "-0.3", color="white")
    plt.text(6.8, -0.4, "-0.1", color="white")
    plt.text(7.85, 7, "0.2", color="white")
    plt.text(8.85, 7.1, "0.3", color="white")
    plt.text(9.85, 7, "0.7", color="white")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g039_usos_recursos_financieros_mexico": plt.gcf()}
