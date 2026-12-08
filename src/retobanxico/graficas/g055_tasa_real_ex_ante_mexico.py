"""Gráfica 055: tasa real ex ante mexico.

Cuaderno consolidado de 2024, celda 115 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    EX = pd.read_csv(datos / "consolidado" / "tasa_exante.csv", encoding="ISO-8859-1")

    EX["Fecha"] = pd.to_datetime(EX["Fecha"], format="%d/%m/%Y")
    EX.set_index("Fecha", inplace=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    p = 2.6

    ax.plot(
        EX["Tasa real ex-ante de corto plazo"],
        color="red",
        label="Tasa real ex-ante de corto plazo",
    )
    ax.axhline(
        y=p,
        linestyle="--",
        color="black",
        label="Tasa neutral de corto plazo en el largo plazo 1/",
    )
    ax.fill_between(
        EX.index,
        EX["Límite inferior"],
        EX["Límite superior"],
        color="grey",
        alpha=0.2,
        edgecolor=None,
        label="Intervalo de la tasa neutral de corto plazo en el largo plazo",
    )

    ax.xaxis.set_major_locator(mdates.YearLocator(base=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    ax.set_xlim(EX.index.min(), EX.index.max())
    pd.to_datetime("2017-01-01")
    end_date = pd.to_datetime("2024-02-28")
    plt.text(
        end_date,
        -1.2,
        "Febrero",
        horizontalalignment="right",
        verticalalignment="bottom",
    )

    plt.legend(frameon=False)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g055_tasa_real_ex_ante_mexico": plt.gcf()}
