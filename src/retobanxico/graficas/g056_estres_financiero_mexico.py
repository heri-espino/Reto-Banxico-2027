"""Gráfica 056: estres financiero mexico.

Cuaderno consolidado de 2024, celda 117 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    df = pd.read_csv(
        datos / "consolidado" / "indice_de_estres.csv", encoding="ISO-8859-1"
    )

    df["Fechas"] = pd.to_datetime(df["Fechas"], format="%d/%m/%Y")

    df_2021_onwards = df

    plt.figure(figsize=(10, 6))
    plt.stackplot(
        df_2021_onwards["Fechas"],
        df_2021_onwards["Deuda"],
        df_2021_onwards["Accionario"],
        df_2021_onwards["Cambiario"],
        df_2021_onwards["Derivados"],
        df_2021_onwards["Instituciones de Crédito"],
        df_2021_onwards["Riesgo País"],
        labels=[
            "Deuda",
            "Accionario",
            "Cambiario",
            "Derivados",
            "Instituciones de Crédito",
            "Riesgo País",
        ],
    )
    start_date = pd.to_datetime("2020-01-01")
    end_date = pd.to_datetime("2023-11-01")
    plt.gca().set_xlim([start_date, end_date])
    plt.legend(frameon=False)

    plt.gca().xaxis.set_major_locator(mdates.YearLocator())
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    plt.gcf().autofmt_xdate()

    plt.xticks(rotation=0)
    plt.ylim(ymin=0, ymax=1.25)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g056_estres_financiero_mexico": plt.gcf()}
