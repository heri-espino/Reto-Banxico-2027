"""Gráfica 019: tasas objetivo internacionales.

Cuaderno consolidado de 2024, celda 45 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    TO = pd.read_csv(datos / "consolidado" / "tasas_objetivo_internacionales.csv")
    TO["Fecha"] = pd.to_datetime(TO["Fecha"], format="mixed")
    TO.set_index("Fecha", inplace=True)
    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.gca().set_xlim(TO.index.min(), TO.index.max())

    plt.plot(TO, label=["EUA", "Zona del euro", "Reino Unido", "Canadá", "Japón"])
    plt.text(
        19800, -1, "Marzo", horizontalalignment="right", verticalalignment="bottom"
    )

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2019-04-30"), TO.index[-1]])
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    plt.legend(frameon=False)
    plt.ylim(-1, 6)
    return {"g019_tasas_objetivo_internacionales": plt.gcf()}
