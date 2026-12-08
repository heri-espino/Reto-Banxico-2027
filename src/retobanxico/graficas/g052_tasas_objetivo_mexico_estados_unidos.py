"""Gráfica 052: tasas objetivo mexico estados unidos.

Cuaderno consolidado de 2024, celda 111 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    T1 = pd.read_csv(datos / "consolidado" / "tasa_objetivo.csv", encoding="ISO-8859-1")
    T1["Fechas"] = pd.to_datetime(T1["Fechas"], format="%d/%m/%y")
    T1.set_index("Fechas", inplace=True)
    T2 = pd.read_csv(datos / "consolidado" / "target_rate.csv", encoding="ISO-8859-1")
    T2["Fechas"] = pd.to_datetime(T2["Fechas"], format="%d/%m/%Y")
    T2.set_index("Fechas", inplace=True)

    T = T1.join(T2, how="inner")
    plt.figure(figsize=(10, 6))
    plt.plot(T["Tasa"], label="México", color="green", linewidth=3)
    plt.plot(T["Target"], label=" EUA", color="#000080")
    plt.fill_between(T.index, T["Tasa"], T["Target"], color="gray", alpha=0.1)
    start_date = pd.to_datetime("2016-01-01")
    end_date = pd.to_datetime("2024-03-22")
    plt.gca().set_xlim([start_date, end_date])
    plt.text(
        end_date,
        -0.28,
        "Marzo",
        horizontalalignment="right",
        verticalalignment="bottom",
    )

    plt.legend(frameon=False)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g052_tasas_objetivo_mexico_estados_unidos": plt.gcf()}
