"""Gráfica 024: pib mexico por actividad.

Cuaderno consolidado de 2024, celda 57 (índice desde cero).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import roman

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""

    def mas_menos(vec):
        cp = []
        cn = []
        for i in vec:
            if i > 0:
                cp.append(i)
                cn.append(0)
            else:
                cp.append(0)
                cn.append(i)
        return cp, cn

    A = pd.read_csv(
        datos / "consolidado" / "pib_por_actividad.csv", encoding="ISO-8859-1"
    )

    pib = A["Total"]
    primarias = A["Primarias"].values
    secundarias = A["Secundarias"].values
    terciarias = A["Terciarias"].values
    positivo = []
    negativo = []
    for i in range(len(pib)):
        if i == 10:
            positivo.append(16)
        else:
            positivo.append(0)
    for i in range(len(pib)):
        if i == 9:
            negativo.append(-16)
        else:
            negativo.append(0)
    x1 = [i for i in range(len(pib))]
    plt.figure(figsize=(10, 6))
    plt.plot(x1, pib, color="black", marker="o", markersize=3)
    plt.bar(x1, positivo, color="grey", width=0.5)
    plt.bar(x1, negativo, color="grey", width=0.5)
    pp, pn = mas_menos(primarias)
    sp, sn = mas_menos(secundarias)
    tp, tn = mas_menos(terciarias)
    plt.bar(x1, pp, color="orange", label="Actividades primarias", width=0.5, alpha=0.8)
    plt.bar(
        x1,
        sp,
        bottom=pp,
        color="red",
        label="Actividades secundarias",
        width=0.5,
        alpha=0.8,
    )
    plt.bar(
        x1,
        tp,
        bottom=np.array(sp) + np.array(pp),
        label="Actividades terciarias",
        color="blue",
        width=0.5,
        alpha=0.8,
    )
    plt.bar(x1, pn, color="orange", width=0.5)
    plt.bar(x1, sn, bottom=pn, color="red", width=0.5)
    plt.bar(x1, tn, bottom=np.array(sn) + np.array(pn), width=0.5, color="blue")
    x = [
        roman.toRoman(1) + "\n2018",
        roman.toRoman(2),
        roman.toRoman(3),
        roman.toRoman(4),
        roman.toRoman(1) + "\n2019",
        roman.toRoman(2),
        roman.toRoman(3),
        roman.toRoman(4),
        roman.toRoman(1) + "\n2020",
        roman.toRoman(2),
        roman.toRoman(3),
        roman.toRoman(4),
        roman.toRoman(1) + "\n 2021",
        roman.toRoman(2),
        roman.toRoman(3),
        roman.toRoman(4),
        roman.toRoman(1) + "\n 2022",
        roman.toRoman(2),
        roman.toRoman(3),
        roman.toRoman(4),
        roman.toRoman(1) + "\n2023",
        roman.toRoman(2),
        roman.toRoman(3),
        roman.toRoman(4),
    ]
    plt.xticks(np.arange(len(x)), x)
    plt.axhline(y=0, color="black", linestyle="-", linewidth=1)
    plt.legend(frameon=False)

    plt.ylim(ymin=-6, ymax=11)
    plt.bar(x1, positivo, color="grey", width=0.5)
    plt.bar(x1, negativo, color="grey", width=0.5)

    value1 = -19
    value2 = 15
    plt.plot([9.75, 10.25], [10, 10], color="white", linewidth=8)
    plt.plot([9.75, 10.25], [10.1, 10.1], color="red", linewidth=3.5)
    plt.plot([9.75, 10.25], [9.9, 9.9], color="red", linewidth=3.5)
    plt.text(9.8, max(value1, -5.4) + 0.1, str(value1), ha="center", va="bottom")

    plt.plot([8.75, 9.10], [-5, -5], color="white", linewidth=8)
    plt.plot([8.75, 9.17], [-5.1, -5.1], color="red", linewidth=3.5)
    plt.plot([8.75, 9.17], [-4.9, -4.9], color="red", linewidth=3.5)
    plt.text(9.1, 9.75, str(value2), ha="center", va="bottom")

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g024_pib_mexico_por_actividad": plt.gcf()}
