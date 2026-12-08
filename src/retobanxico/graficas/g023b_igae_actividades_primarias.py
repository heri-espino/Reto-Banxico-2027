"""Gráfica 023b: igae actividades primarias.

Cuaderno consolidado de 2024, celda 55 (segundo panel).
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
    plt.plot(IGAE["APD"], label="Actividades primarias", color="orange")

    plt.plot(IGAE["APT"], linestyle="--", color="orange")
    plt.legend(frameon=False)

    plt.text(IGAE.index[-5], 90 + 0.5, "Diciembre", ha="center", va="bottom")
    start_date = pd.to_datetime("2017-01-01")
    end_date = pd.to_datetime("2023-12-01")
    plt.gca().set_xlim([start_date, end_date])
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g023b_igae_actividades_primarias": plt.gcf()}
