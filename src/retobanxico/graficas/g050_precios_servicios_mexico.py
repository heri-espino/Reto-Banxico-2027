"""Gráfica 050: precios servicios mexico.

Cuaderno consolidado de 2024, celda 109 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    servicios = pd.read_csv(datos / "consolidado" / "precios_servicios.csv")
    _fig, ax = plt.subplots(figsize=(10, 6))

    servicios["Fecha"] = pd.to_datetime(
        servicios["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    servicios.set_index("Fecha", inplace=True)

    plt.plot(
        servicios.index,
        servicios["Servicios"],
        color="#ffab03",
        label="Servicios",
        linestyle="--",
    )
    plt.plot(
        servicios.index,
        servicios["Vivienda"],
        color="#fc3903",
        label="Vivienda",
        marker="o",
        markersize=3,
    )
    plt.plot(
        servicios.index,
        servicios["Educacion"],
        color="#0a516d",
        label="Educación",
        linestyle=":",
        linewidth=2.5,
    )
    plt.plot(
        servicios.index,
        servicios["Distintos"],
        color="#442433",
        label="Servicios distintos a la vivienda y educación",
    )

    plt.text(19570, 0.9, "1ro febrero")

    plt.xlim([pd.Timestamp("2019-01-01"), servicios.index[-1]])

    plt.legend(frameon=False, loc="upper left")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g050_precios_servicios_mexico": plt.gcf()}
