"""Gráfica 057: condiciones financieras mexico.

Cuaderno consolidado de 2024, celda 119 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    # Reading the CSV file
    df = pd.read_csv(
        datos / "consolidado" / "indice_de_condiciones.csv", encoding="ISO-8859-1"
    )

    # Converting dates
    df["Fechas"] = pd.to_datetime(df["Fechas"], format="%d/%m/%Y")

    # Filtering to keep only data from 2017 onwards
    df_2021_onwards = df[df["Fechas"] >= pd.to_datetime("2017-01-01")]

    plt.figure(figsize=(10, 6))

    # Plotting the stackplot
    plt.stackplot(
        df_2021_onwards["Fechas"],
        df_2021_onwards["Mercado cambiario"],
        df_2021_onwards["Mercado accionario"],
        df_2021_onwards["Variables macroeconómicas"],
        df_2021_onwards["Otros"],
        df_2021_onwards["Condiciones financieras externas"],
        df_2021_onwards["Mercado de deuda"],
        df_2021_onwards["Riesgo país"],
        labels=[
            "Mercado cambiario",
            "Mercado accionario",
            "Variables macroeconómicas",
            "Otros",
            "Condiciones financieras externas",
            "Mercado de deuda",
            "Riesgo país",
        ],
        colors=[
            "#DC143C",
            "#FF8C00",
            "#006400",
            "#5F9EA0",
            "black",
            "#00008B",
            "#DAA520",
        ],
    )

    # Plotting the ICF line
    plt.plot(
        df_2021_onwards["Fechas"],
        df_2021_onwards["ICF"],
        color="black",
        linewidth=2,
        label="ICF",
    )

    # Setting up the legend
    plt.legend(frameon=False, fontsize="small")

    # Setting the x-axis labels and format
    plt.gca().xaxis.set_major_locator(mdates.YearLocator())
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    # Setting explicit limits for the x-axis
    start_date = pd.to_datetime("2017-01-01")
    end_date = pd.to_datetime("2023-11-01")
    plt.gca().set_xlim([start_date, end_date])

    # Formatting the x-axis dates
    plt.gcf().autofmt_xdate()
    plt.axhline(y=0, linewidth=0.5, color="black")
    plt.ylim(ymin=-1, ymax=5)
    plt.xticks(rotation=0)
    # Customizing the plot to improve aesthetics
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    # Saving the figure

    # Showing the plot
    return {"g057_condiciones_financieras_mexico": plt.gcf()}
