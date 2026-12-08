"""Gráfica 013a: bonos 10 anios economias avanzadas.

Cuaderno consolidado de 2024, celda 28 (índice desde cero).
"""

from datetime import datetime

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    EUA = pd.read_csv(datos / "consolidado" / "bonos_10_anios_eua.csv")
    UK = pd.read_csv(datos / "consolidado" / "bonos_10_anios_reino_unido.csv")
    JAP = pd.read_csv(datos / "consolidado" / "bonos_10_anios_japon.csv")
    ALE = pd.read_csv(datos / "consolidado" / "bonos_10_anios_alemania.csv")

    EUA["Fecha"] = pd.to_datetime(EUA["Fecha"], format="%d/%m/%y", errors="coerce")
    UK["Fecha"] = pd.to_datetime(UK["Fecha"], format="%d/%m/%y", errors="coerce")
    JAP["Fecha"] = pd.to_datetime(JAP["Fecha"], format="%d/%m/%y", errors="coerce")
    ALE["Fecha"] = pd.to_datetime(ALE["Fecha"], format="%d/%m/%y", errors="coerce")

    A = pd.merge(EUA, UK, on="Fecha", how="inner")
    A = pd.merge(A, JAP, on="Fecha", how="inner")
    A = pd.merge(A, ALE, on="Fecha", how="inner")

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(A["Fecha"], A["EUA"], label="EUA", color="#9ACD32", linewidth=1.5)
    plt.plot(A["Fecha"], A["UK"], label="Reino Unido", color="#FF6347", linewidth=1.5)
    plt.plot(A["Fecha"], A["Japon"], label="Japón", color="#17BECF", linewidth=1.5)
    plt.plot(A["Fecha"], A["Alemania"], label="Alemania", color="gray", linewidth=1.5)
    plt.axhline(y=0, linewidth=0.5, color="black")
    plt.legend(frameon=False)

    date_format = mdates.DateFormatter("%Y")
    ax.xaxis.set_major_formatter(date_format)
    ax.xaxis.set_major_locator(mdates.YearLocator())

    ax.set_xlim(left=A["Fecha"].min())

    start_date = datetime(2020, 1, 1)
    ax.set_xlim(left=start_date)

    plt.text(19780, -1.05, "Marzo")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g013a_bonos_10_anios_economias_avanzadas": plt.gcf()}
