"""Gráfica 026: puestos trabajo mexico.

Cuaderno consolidado de 2024, celda 61 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    puestos = pd.read_csv(datos / "consolidado" / "puestos_trabajo.csv")

    puestos["Fecha"] = pd.to_datetime(
        puestos["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    puestos.set_index("Fecha", inplace=True)

    puestos_ocupada = puestos.dropna(subset=["Ocupada"])

    _fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(
        puestos.index,
        puestos["IMSS"],
        color="#4169E1",
        label="Puestos de trabajo afiliados al IMSS 1/",
        marker="o",
        markersize=3,
    )
    ax.plot(puestos.index, puestos["IGAE"], color="#6B8E23", label="IGAE")
    ax.plot(
        puestos_ocupada.index,
        puestos_ocupada["Ocupada"],
        color="#cc2a41",
        label="Población ocupada",
        linestyle="--",
    )

    plt.text(19552, 76.2, "Diciembre", color="#6B8E23")
    plt.text(19622, 77.2, "Enero", color="#4169E1")
    plt.text(19596, 75, "IV Trim.", color="#cc2a41")

    plt.xlim([pd.Timestamp("2019-01-01"), puestos.index[-1]])

    ax.legend(frameon=False)

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g026_puestos_trabajo_mexico": plt.gcf()}
