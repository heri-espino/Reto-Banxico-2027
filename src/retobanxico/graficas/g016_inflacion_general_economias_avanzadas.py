"""Gráfica 016: inflacion general economias avanzadas.

Cuaderno consolidado de 2024, celda 39 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    infEA = pd.read_csv(datos / "consolidado" / "inflacion_general_avanzadas.csv")
    infEA["Periodo"] = pd.to_datetime(
        infEA["Periodo"], format="%d/%m/%y", errors="coerce"
    )
    infEA.set_index("Periodo", inplace=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(infEA.index, infEA["EstadosUnidosPCE"])
    plt.plot(infEA.index, infEA["EstadosUnidosIPC"])
    plt.plot(infEA.index, infEA["ZonaEuro"])
    plt.plot(infEA.index, infEA["Japon"])
    plt.plot(infEA.index, infEA["ReinoUnido"])
    plt.plot(infEA.index, infEA["Canada"])

    plt.axhline(y=0, alpha=0.5, color="black", linewidth=0.8)

    plt.ylim(-3, 12)

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2019-01-01"), infEA.index[-1]])

    plt.legend(
        [
            "EUA (PCE) 1/",
            "EUA (IPC)",
            "Zona del euro",
            "Japón",
            "Reino Unido 2/",
            "Canadá",
        ],
        frameon=False,
    )

    plt.text(infEA.index[-1], -2.3, "Febrero", ha="right", va="bottom")
    plt.text(infEA.index[-1], -2.9, "Enero", ha="right", va="bottom", color="#1f77b4")
    return {"g016_inflacion_general_economias_avanzadas": plt.gcf()}
