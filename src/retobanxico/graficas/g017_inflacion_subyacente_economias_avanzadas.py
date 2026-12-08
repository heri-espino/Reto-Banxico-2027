"""Gráfica 017: inflacion subyacente economias avanzadas.

Cuaderno consolidado de 2024, celda 41 (índice desde cero).
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    infsea = pd.read_csv(datos / "consolidado" / "inflacion_subyacente_avanzadas.csv")
    infsea["Periodo"] = pd.to_datetime(
        infsea["Periodo"], format="%d/%m/%y", errors="coerce"
    )
    infsea.set_index("Periodo", inplace=True)

    _fig, ax = plt.subplots(figsize=(10, 6))

    plt.plot(infsea.index, infsea["EstadosUnidosPCE"])
    plt.plot(infsea.index, infsea["EstadosUnidosIPC"])
    plt.plot(infsea.index, infsea["ZonaEuro"])
    plt.plot(infsea.index, infsea["Japon"])
    plt.plot(infsea.index, infsea["ReinoUnido"])
    plt.plot(infsea.index, infsea["Canada"])

    plt.axhline(y=0, alpha=0.5, color="black", linewidth=0.8)

    plt.ylim(-3, 12)

    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    plt.xlim([pd.Timestamp("2019-01-01"), infsea.index[-1]])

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

    plt.text(infsea.index[-1], -2.3, "Febrero", ha="right", va="bottom")
    plt.text(infsea.index[-1], -2.9, "Enero", ha="right", va="bottom", color="#1f77b4")
    return {"g017_inflacion_subyacente_economias_avanzadas": plt.gcf()}
