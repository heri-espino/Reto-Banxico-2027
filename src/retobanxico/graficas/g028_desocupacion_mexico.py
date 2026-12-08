"""Gráfica 028: desocupacion mexico.

Cuaderno consolidado de 2024, celda 65 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    desempleo = pd.read_csv(datos / "consolidado" / "desocupacion.csv")
    _fig, ax = plt.subplots(figsize=(10, 6))

    desempleo["Fecha"] = pd.to_datetime(
        desempleo["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    desempleo.set_index("Fecha", inplace=True)

    plt.plot(desempleo.index, desempleo["Hombres"], color="#4169E1", label="Hombres")
    plt.plot(
        desempleo.index,
        desempleo["Mujeres"],
        color="#6B8E23",
        label="Mujeres",
        linestyle="--",
    )

    plt.text(19480, 2.4, "Diciembre")

    plt.xlim([pd.Timestamp("2017-01-01"), pd.Timestamp("2024-01-01")])

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.legend(frameon=False, loc="upper left")
    return {"g028_desocupacion_mexico": plt.gcf()}
