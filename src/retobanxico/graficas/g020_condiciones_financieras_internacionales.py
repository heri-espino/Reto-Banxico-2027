"""Gráfica 020: condiciones financieras internacionales.

Cuaderno consolidado de 2024, celda 47 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    EX = pd.read_csv(
        datos / "consolidado" / "indice_de_condiciones_financieras.csv",
        encoding="ISO-8859-1",
    )

    EX["Fecha"] = pd.to_datetime(EX["Fecha"], format="%d/%m/%Y")
    EX.set_index("Fecha", inplace=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(EX["NFCI"], color="red", linewidth=2)
    ax.axhline(y=0, linewidth=0.5, color="black")

    ax.xaxis.set_major_locator(mdates.YearLocator(base=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    ax.set_xlim(EX.index.min(), EX.index.max())

    plt.text(
        EX.index[-1],
        -0.75,
        "Marzo",
        horizontalalignment="right",
        verticalalignment="bottom",
    )
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g020_condiciones_financieras_internacionales": plt.gcf()}
