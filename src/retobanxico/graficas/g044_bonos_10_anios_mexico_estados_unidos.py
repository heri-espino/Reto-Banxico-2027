"""Gráfica 044: bonos 10 anios mexico estados unidos.

Cuaderno consolidado de 2024, celda 98 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    EUA = pd.read_csv(
        datos / "consolidado" / "bonos_10_anios_eua_correlacion.csv",
        encoding="ISO-8859-1",
    )
    MX = pd.read_csv(
        datos / "consolidado" / "bonos_10_anios_mexico_correlacion.csv",
        encoding="ISO-8859-1",
    )

    EUA["Fecha"] = EUA["Fecha"].str.replace(".", "/")
    MX["Fecha"] = MX["Fecha"].str.replace(".", "/")

    df_merged = pd.merge(EUA, MX, on="Fecha", how="inner", suffixes=("_EUA", "_MX"))

    df_merged["Fecha"] = pd.to_datetime(df_merged["Fecha"], format="%d/%m/%Y")

    A = df_merged.sort_values(by="Fecha", ascending=True)

    A = A[A["Fecha"] >= pd.to_datetime("2006-01-01")]
    A = A[(A != 0).all(axis=1)]
    plt.figure(figsize=(10, 6))

    plt.plot(A["Fecha"], A["EUA"], label="EUA", color="midnightblue", linewidth=1.5)
    plt.plot(A["Fecha"], A["MX"], label="México", color="green", linewidth=3)
    start_date = pd.to_datetime("2020-01-01")
    end_date = pd.to_datetime("2024-03-13")
    plt.gca().set_xlim([start_date, end_date])
    plt.text(
        end_date, 0.1, "Marzo", horizontalalignment="right", verticalalignment="bottom"
    )

    plt.axhline(y=0, linewidth=0.5, color="black")
    plt.legend(frameon=False)

    ax = plt.gca()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    date_format = mdates.DateFormatter("%Y")
    ax.xaxis.set_major_formatter(date_format)
    ax.xaxis.set_major_locator(mdates.YearLocator())

    ax.set_xlim([pd.to_datetime("2018-01-01"), A["Fecha"].max()])
    return {"g044_bonos_10_anios_mexico_estados_unidos": plt.gcf()}
