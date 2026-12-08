"""Gráfica 043: bonos 3 anios mexico.

Cuaderno consolidado de 2024, celda 96 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    A = pd.read_csv(datos / "consolidado" / "bonos_3_anios_mexico.csv")

    _fig, ax = plt.subplots(figsize=(10, 6))

    A["Fecha"] = pd.to_datetime(A["Fecha"], format="%d/%m/%y", errors="coerce")
    A.set_index("Fecha", inplace=True)

    plt.plot(A.index, A["3A"], color="#008000")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.text(19695, 3.8, "Marzo")

    plt.xlim([pd.Timestamp("2019-01-01"), A.index[-1]])
    return {"g043_bonos_3_anios_mexico": plt.gcf()}
