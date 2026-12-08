"""Gráfica 058: calificaciones crediticias mexico.

Cuaderno consolidado de 2024, celda 121 (índice desde cero).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FixedLocator

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    # Datos proporcionados por el usuario

    ################ Tres gráficas
    plt.figure(figsize=(10, 10))  # Ajusta el tamaño para acomodar las tres gráficas
    new_credit_ratings = ["A-", "BBB+", "BBB", "BBB-", "BB+", "BB", "BB-", "B+"]
    for i in range(1, 4):
        ax = plt.subplot(3, 1, i)  # 3 filas, 1 columna, índice i

        rating_to_num = {rating: i for i, rating in enumerate(new_credit_ratings)}

        if i == 1:  # Crear 3 gráficas
            df = pd.read_csv(datos / "consolidado" / "calificacion_fitch.csv")
            new_credit_ratings = ["B+", "BB-", "BB", "BB+", "BBB-", "BBB", "BBB+", "A-"]
            rating_to_num = {rating: i for i, rating in enumerate(new_credit_ratings)}
            bb_plus_pos = rating_to_num["BB+"]

        if i == 2:
            df = pd.read_csv(datos / "consolidado" / "calificacion_sp.csv")
            new_credit_ratings = ["B+", "BB-", "BB", "BB+", "BBB-", "BBB", "BBB+", "A-"]
            rating_to_num = {rating: i for i, rating in enumerate(new_credit_ratings)}
            bb_plus_pos = rating_to_num["BB+"]

        if i == 3:
            df = pd.read_csv(datos / "consolidado" / "calificacion_moodys.csv")
            new_credit_ratings = [
                "B3",
                "B2",
                "B1",
                "Ba3",
                "Ba2",
                "Ba1",
                "Baa3",
                "Baa2",
                "Baa1",
                "A3",
            ]
            rating_to_num = {rating: i for i, rating in enumerate(new_credit_ratings)}
            bb_plus_pos = rating_to_num["Baa3"]

        df["Fecha"] = pd.to_datetime(
            df["Fecha"], format="%d/%m/%Y"
        )  # Asegúrate de que 'Fecha' está en el formato correcto
        df.sort_values("Fecha", inplace=True)
        df["CalNum"] = df["Cal"].map(rating_to_num).ffill()

        # Agregar una segunda columna con calificaciones 'B+'
        # Asignar 'B+' a la nueva columna
        df["CalNum_B_plus"] = df["Cal_B_plus"].map(rating_to_num)
        # Dibujar las líneas para mostrar la tendencia de las calificaciones originales y 'B+'
        ax.plot(df["Fecha"], df["CalNum"], marker="o", linestyle="-", color="black")
        ax.plot(
            df["Fecha"], df["CalNum_B_plus"], marker="o", linestyle="-", color="blue"
        )

        # Rellenar el fondo con verde desde 'BB+' hacia arriba

        ax.fill_between(
            df["Fecha"],
            bb_plus_pos + 0.5,
            len(new_credit_ratings) - 1,
            color="green",
            alpha=0.3,
        )
        ax.fill_between(df["Fecha"], bb_plus_pos + 0.5, 0, color="red", alpha=0.5)

        # Configurar las etiquetas del eje y y girar las etiquetas del eje x
        ax.yaxis.set_major_locator(FixedLocator(range(len(new_credit_ratings))))
        ax.set_yticklabels(new_credit_ratings)

        if i == 1:
            plt.title("Fitch", fontweight="bold")
            ax.xaxis.set_visible(False)
            ax.text(
                df["Fecha"].iloc[-4],
                bb_plus_pos + 1.3,
                "Perspectiva estable BBB-",
                fontsize=12,
                color="black",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-28],
                bb_plus_pos + 1.3,
                "México",
                fontsize=12,
                color="black",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-4],
                bb_plus_pos - 1.75,
                "Perspectiva estable B+",
                fontsize=12,
                color="blue",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-28],
                bb_plus_pos - 1.75,
                "Pemex",
                fontsize=12,
                color="blue",
                ha="right",
            )
        if i == 2:
            plt.title("S&P", fontweight="bold")
            ax.xaxis.set_visible(False)
            ax.text(
                df["Fecha"].iloc[-4],
                bb_plus_pos + 2.3,
                "Perspectiva estable BBB",
                fontsize=12,
                color="black",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-28],
                bb_plus_pos + 2.3,
                "México",
                fontsize=12,
                color="black",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-4],
                bb_plus_pos + 1.305,
                "Perspectiva estable BBB",
                fontsize=12,
                color="blue",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-28],
                bb_plus_pos + 1.305,
                "Pemex",
                fontsize=12,
                color="blue",
                ha="right",
            )
        if i == 3:
            plt.title("Moody´s", fontweight="bold")
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
            ax.text(
                df["Fecha"].iloc[-5],
                bb_plus_pos + 1.3,
                "Perspectiva estable Baa2",
                fontsize=12,
                color="black",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-28],
                bb_plus_pos + 2.3,
                "México",
                fontsize=12,
                color="black",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-5],
                bb_plus_pos - 3.7,
                "Perspectiva negativa B3",
                fontsize=12,
                color="blue",
                ha="right",
            )
            ax.text(
                df["Fecha"].iloc[-28],
                bb_plus_pos - 2.65,
                "Pemex",
                fontsize=12,
                color="blue",
                ha="right",
            )

        # Estilizar los ejes
        plt.gca().spines["top"].set_visible(False)
        plt.gca().spines["right"].set_visible(False)

    # Ajustar el layout y mostrar la figura
    plt.tight_layout()
    return {"g058_calificaciones_crediticias_mexico": plt.gcf()}
