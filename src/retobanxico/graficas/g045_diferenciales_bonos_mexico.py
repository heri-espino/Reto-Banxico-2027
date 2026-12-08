"""Gráfica 045: diferenciales bonos mexico.

Cuaderno consolidado de 2024, celda 100 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    da = pd.read_csv(datos / "consolidado" / "bonos_10_anios_mexico.csv")
    ta = pd.read_csv(datos / "consolidado" / "bonos_3_anios_mexico.csv")
    treintaa = pd.read_csv(datos / "consolidado" / "bonos_30_anios_mexico.csv")
    ca = pd.read_csv(datos / "consolidado" / "bonos_5_anios_mexico.csv")
    sm = pd.read_csv(datos / "consolidado" / "bonos_6_meses_mexico.csv")
    tm = pd.read_csv(datos / "consolidado" / "bonos_3_meses_mexico.csv")

    A = pd.merge(da, ta, on="Fecha", how="inner")
    A = pd.merge(treintaa, A, on="Fecha", how="inner")
    A = pd.merge(ca, A, on="Fecha", how="inner")
    A = pd.merge(sm, A, on="Fecha", how="inner")
    A = pd.merge(tm, A, on="Fecha", how="inner")

    A["Resta1"] = (A["10A"] - A["3M"]) * 100
    A["Resta2"] = (A["30A"] - A["3A"]) * 100

    _fig, ax = plt.subplots(figsize=(10, 6))

    A["Fecha"] = pd.to_datetime(A["Fecha"], format="%d/%m/%y", errors="coerce")
    A.set_index("Fecha", inplace=True)

    plt.plot(A.index, A["Resta1"], color="#008000", label="10 años - 3 meses")
    plt.plot(A.index, A["Resta2"], color="#A52A2A", label="30 años - 5 años")

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.text(19690, -310, "Marzo")

    plt.xlim([pd.Timestamp("2019-01-01"), A.index[-1]])

    plt.legend(frameon=False, loc="lower left")

    plt.axhline(y=0, alpha=0.3, color="black")
    return {"g045_diferenciales_bonos_mexico": plt.gcf()}
