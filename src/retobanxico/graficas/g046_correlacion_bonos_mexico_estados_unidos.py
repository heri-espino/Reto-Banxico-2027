"""Gráfica 046: correlacion bonos mexico estados unidos.

Cuaderno consolidado de 2024, celda 98 (segundo panel).
"""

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
    end_date = pd.to_datetime("2024-03-13")

    datos_mx = A["MX"]
    datos_us = A["EUA"]
    ventana = 257 * 5
    correlaciones = datos_mx.rolling(window=ventana).corr(datos_us)
    plt.figure(figsize=(10, 6))
    correlaciones.dropna()
    plt.gca().set_xlim([pd.to_datetime("2014-01-01"), A["Fecha"].max()])
    plt.ylim(ymin=0, ymax=1)
    plt.plot(
        A["Fecha"][-len(correlaciones) :],
        correlaciones,
        color="darkblue",
        marker="o",
        markersize=4,
    )
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    plt.text(
        end_date, 0.01, "Marzo", horizontalalignment="right", verticalalignment="bottom"
    )
    return {"g046_correlacion_bonos_mexico_estados_unidos": plt.gcf()}
