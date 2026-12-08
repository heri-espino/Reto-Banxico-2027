"""Gráfica 023a: igae total secundarias terciarias.

Cuaderno consolidado de 2024, celda 55 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    IGAE = pd.read_csv(datos / "consolidado" / "igae_separado.csv")

    IGAE["ANO"] = pd.to_datetime(IGAE["ANO"], format="%d/%m/%Y")
    IGAE.set_index("ANO", inplace=True)

    plt.figure(figsize=(10, 6))
    plt.plot(IGAE["TD"], label="Total", color="black")
    plt.plot(IGAE["ASD"], label="Actividades secundarias", color="red")
    plt.plot(IGAE["ATD"], label="Actividades terciarias", color="blue")
    plt.plot(IGAE["TT"], color="black", linestyle="--")
    plt.plot(IGAE["AST"], linestyle="--", color="red")
    plt.plot(IGAE["ATT"], linestyle="--", color="blue")

    plt.legend(frameon=False, loc="lower left")
    plt.text(IGAE.index[-5], 69 + 0.5, "Diciembre", ha="center", va="bottom")

    start_date = pd.to_datetime("2017-01-01")
    end_date = pd.to_datetime("2023-12-01")
    plt.gca().set_xlim([start_date, end_date])
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g023a_igae_total_secundarias_terciarias": plt.gcf()}
