"""Gráfica 027: participacion laboral mexico.

Cuaderno consolidado de 2024, celda 63 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    participacion = pd.read_csv(datos / "consolidado" / "participacion_laboral.csv")
    _fig, ax = plt.subplots(figsize=(10, 6))

    participacion["Fecha"] = pd.to_datetime(
        participacion["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    participacion.set_index("Fecha", inplace=True)

    plt.plot(
        participacion.index, participacion["Ocupada"], color="#cc2a41", label="Índice"
    )
    plt.plot(
        participacion.index,
        participacion["Tendencia"],
        color="#cc2a41",
        linestyle="--",
        label="Tendencia",
    )

    plt.text(19481, 46.7, "Diciembre")
    plt.legend(frameon=False)

    ax.xaxis_date()
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2017-01-01"), pd.Timestamp("2024-01-01")])
    return {"g027_participacion_laboral_mexico": plt.gcf()}
