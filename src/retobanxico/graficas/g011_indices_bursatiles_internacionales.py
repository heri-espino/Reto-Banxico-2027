"""Gráfica 011: indices bursatiles internacionales.

Cuaderno consolidado de 2024, celda 24 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    SP = pd.read_csv(datos / "consolidado" / "sp500.csv")
    SP["Fecha"] = pd.to_datetime(SP["Fecha"], format="%d/%m/%y", errors="coerce")
    SP.set_index("Fecha", inplace=True)

    FTSE = pd.read_csv(datos / "consolidado" / "ftse100.csv")
    FTSE["Fecha"] = pd.to_datetime(FTSE["Fecha"], format="%d/%m/%y", errors="coerce")
    FTSE.set_index("Fecha", inplace=True)

    DAX = pd.read_csv(datos / "consolidado" / "dax.csv")
    DAX["Fecha"] = pd.to_datetime(DAX["Fecha"], format="%d/%m/%y", errors="coerce")
    DAX.set_index("Fecha", inplace=True)

    NIK = pd.read_csv(datos / "consolidado" / "nikkei225.csv")
    NIK["Fecha"] = pd.to_datetime(NIK["Fecha"], format="%d/%m/%y", errors="coerce")
    NIK.set_index("Fecha", inplace=True)

    Y = pd.merge(SP, FTSE, how="inner", left_index=True, right_index=True)
    W = pd.merge(Y, DAX, how="inner", left_index=True, right_index=True)
    Z = pd.merge(W, NIK, how="inner", left_index=True, right_index=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(Z.index, Z["S&P500"], color="gray", label="S&P 500")
    plt.plot(Z.index, Z["FTSE100"], color="#FF6347", label="FTSE 100")
    plt.plot(Z.index, Z["NIKKEI225"], color="#17becf", label="NIKKEI 225")
    plt.plot(Z.index, Z["DAX"], color="#9ACD32", label="DAX")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2019-01-01"), Z.index[-1]])

    plt.text(19690, 70, "Marzo")

    plt.legend(frameon=False, loc="upper left")
    return {"g011_indices_bursatiles_internacionales": plt.gcf()}
