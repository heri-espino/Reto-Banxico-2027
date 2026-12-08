"""Gráfica 049: precios mercancias mexico.

Cuaderno consolidado de 2024, celda 107 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    merca = pd.read_csv(datos / "consolidado" / "precios_mercancias.csv")
    _fig, ax = plt.subplots(figsize=(10, 6))

    merca["Fecha"] = pd.to_datetime(merca["Fecha"], format="%d/%m/%y", errors="coerce")
    merca.set_index("Fecha", inplace=True)

    plt.plot(
        merca.index,
        merca["Mercancias"],
        color="#ffab03",
        label="Mercancías",
        linestyle="--",
    )
    plt.plot(
        merca.index,
        merca["Alimentos"],
        color="#fc3903",
        label="Alimentos, bebidas y tabaco",
        marker="o",
        markersize=3,
    )
    plt.plot(merca.index, merca["Resto"], color="#0a516d", label="Resto de mercancías")

    plt.text(19570, 1.5, "1ro febrero")

    plt.xlim([pd.Timestamp("2019-01-01"), merca.index[-1]])

    plt.legend(frameon=False, loc="upper left")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g049_precios_mercancias_mexico": plt.gcf()}
