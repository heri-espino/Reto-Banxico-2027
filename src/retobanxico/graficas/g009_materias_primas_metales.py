"""Gráfica 009: materias primas metales.

Cuaderno consolidado de 2024, celda 20 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    GSCI = pd.read_csv(datos / "consolidado" / "indice_gsci.csv")
    GSCI["Fecha"] = pd.to_datetime(GSCI["Fecha"], format="%d/%m/%y", errors="coerce")
    GSCI.set_index("Fecha", inplace=True)

    Iron = pd.read_csv(datos / "consolidado" / "hierro.csv")
    Iron["Fecha"] = pd.to_datetime(Iron["Fecha"], format="%d/%m/%y", errors="coerce")
    Iron.set_index("Fecha", inplace=True)

    Niquel = pd.read_csv(datos / "consolidado" / "niquel.csv")
    Niquel["Fecha"] = pd.to_datetime(
        Niquel["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    Niquel.set_index("Fecha", inplace=True)

    Gold = pd.read_csv(datos / "consolidado" / "oro.csv")
    Gold["Fecha"] = pd.to_datetime(Gold["Fecha"], format="%d/%m/%y", errors="coerce")
    Gold.set_index("Fecha", inplace=True)

    Aluminio = pd.read_csv(datos / "consolidado" / "aluminio.csv")
    Aluminio["Fecha"] = pd.to_datetime(
        Aluminio["Fecha"], format="%d/%m/%y", errors="coerce"
    )
    Aluminio.set_index("Fecha", inplace=True)

    Cobre = pd.read_csv(datos / "consolidado" / "cobre.csv")
    Cobre["Fecha"] = pd.to_datetime(Cobre["Fecha"], format="%d/%m/%y", errors="coerce")
    Cobre.set_index("Fecha", inplace=True)

    Plata = pd.read_csv(datos / "consolidado" / "plata.csv")
    Plata["Fecha"] = pd.to_datetime(Plata["Fecha"], format="%d/%m/%y", errors="coerce")
    Plata.set_index("Fecha", inplace=True)

    Y1 = pd.merge(GSCI, Niquel, how="inner", left_index=True, right_index=True)
    Y2 = pd.merge(Y1, Plata, how="inner", left_index=True, right_index=True)
    Y3 = pd.merge(Y2, Gold, how="inner", left_index=True, right_index=True)
    Y4 = pd.merge(Y3, Aluminio, how="inner", left_index=True, right_index=True)
    Y5 = pd.merge(Y4, Cobre, how="inner", left_index=True, right_index=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(Y5.index, Y5["GSCI"], color="#8B4513", label="Met. Ind. (GSCI)")
    plt.plot(Y5.index, Y5["Plata"], color="#708090", label="Plata")
    plt.plot(Y5.index, Y5["Niquel"], color="#DB7093", label="Níquel")
    plt.plot(Y5.index, Y5["Gold"], color="#9ACD32", label="Oro")
    plt.plot(Y5.index, Y5["Aluminio"], color="#FF6347", label="Aluminio")
    plt.plot(Y5.index, Y5["Cobre"], color="#17becf", label="Cobre")

    plt.xlim([pd.Timestamp("2019-01-01"), Y5.index[-1]])

    plt.ylim(50, 400)
    plt.text(19700, 55, "Marzo")

    plt.legend(frameon=False, loc="upper left")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    return {"g009_materias_primas_metales": plt.gcf()}
