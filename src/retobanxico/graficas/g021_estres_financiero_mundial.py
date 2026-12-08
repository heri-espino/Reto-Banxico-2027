"""Gráfica 021: estres financiero mundial.

Cuaderno consolidado de 2024, celda 49 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    df = pd.read_csv(
        datos / "consolidado" / "indice_de_estres_mundial.csv", encoding="ISO-8859-1"
    )

    df["Fechas"] = pd.to_datetime(df["Fechas"], format="%d/%m/%Y")

    df_2021_onwards = df

    plt.figure(figsize=(10, 6))

    plt.stackplot(
        df_2021_onwards["Fechas"],
        df_2021_onwards["Credit"],
        df_2021_onwards["Equity valuation"],
        df_2021_onwards["Safe assets"],
        df_2021_onwards["Volatility"],
        df_2021_onwards["Funding"],
        labels=[
            "Crédito",
            "Accionario",
            "Activos seguros",
            "Volatilidad",
            "Financiamiento",
        ],
        colors=["gold", "blue", "green", "red", "orange"],
    )
    plt.plot(
        df_2021_onwards["Fechas"],
        df_2021_onwards["OFR FSI"],
        color="black",
        label="FSI",
    )
    start_date = pd.to_datetime("2022-01-01")
    end_date = pd.to_datetime("2024-03-06")
    plt.text(
        end_date, -2.5, "Marzo", horizontalalignment="right", verticalalignment="bottom"
    )
    plt.gca().set_xlim([start_date, end_date])
    plt.legend(frameon=False)

    plt.gca().xaxis.set_major_locator(mdates.YearLocator())
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    plt.ylim(ymax=4, ymin=-2.5)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g021_estres_financiero_mundial": plt.gcf()}
