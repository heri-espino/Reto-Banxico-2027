"""Gráfica 063: indices bursatiles borrador.

Ensayo de 2024, indices_bursatiles.ipynb.
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    # Principales índices accionarios

    indices = pd.read_csv(datos / "ensayo" / "indices.csv")
    _fig, ax = plt.subplots()

    indices["Fecha"] = pd.to_datetime(
        indices["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    indices.set_index("Fecha", inplace=True)

    plt.plot(indices.index, indices["S&P500"], color="#FF4500", label="S&P 500")
    plt.plot(indices.index, indices["Nikkei"], color="#9ACD32", label="Nikkei 225")
    plt.plot(indices.index, indices["Ftse"], color="#17becf", label="FTSE 100")
    plt.plot(indices.index, indices["DJ"], color="#FFD700", label="DJIA")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.legend(frameon=False)
    return {"g063_indices_bursatiles_borrador": plt.gcf()}
