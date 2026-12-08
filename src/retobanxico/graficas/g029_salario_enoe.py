"""Gráfica 029: salario enoe.

Cuaderno consolidado de 2024, celda 67 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    salario = pd.read_csv(datos / "consolidado" / "salario_enoe.csv")
    salario["Fecha"] = pd.to_datetime(
        salario["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    salario.set_index("Fecha", inplace=True)

    _fig, ax1 = plt.subplots(figsize=(10, 6))

    ax1.bar(
        salario.index,
        salario["Nominal"],
        width=60,
        color="#778899",
        align="center",
        label="Nominal",
    )

    ax1.plot(salario.index, salario["Real"], color="red", label="Real")

    plt.legend(frameon=False, loc="upper left")

    ax1.xaxis_date()
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    plt.axhline(y=0, alpha=0.5, color="black", linewidth=0.6)

    ax1.spines["right"].set_visible(False)
    ax1.spines["top"].set_visible(False)

    plt.text(19600, -3, "IV Trim.")
    return {"g029_salario_enoe": plt.gcf()}
