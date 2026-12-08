"""Gráfica 064: pib mexico borrador.

Ensayo de 2024, panel de PIB del borrador Panorama macroeconómico.
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    pibm = pd.read_csv(datos / "ensayo" / "pib_mexico_borrador.csv")
    pibm["Period"] = pd.to_datetime(pibm["Period"], format="%d/%m/%y", errors="coerce")
    pibm.set_index("Period", inplace=True)

    fig, ax1 = plt.subplots(figsize=(10, 6))

    pibm_reset = pibm.reset_index()

    bar_plot = ax1.bar(
        pibm_reset.index,
        pibm_reset["VariacionTrimestral"],
        label="Variaciones trimestrales",
        color="#308344",
    )
    ax1.tick_params(axis="y")
    ax1.set_ylim(-6, 4)

    ax2 = ax1.twinx()
    line_plot = ax2.plot(
        pibm_reset.index, pibm_reset["Indice"], color="red", label="Índice"
    )
    ax2.tick_params(axis="y")
    ax2.set_ylim(76, 116)

    plt.axhline(y=100, alpha=0.5, color="black", linewidth=0.6)
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)

    inicio_anio = pibm_reset.loc[pibm_reset["Period"].dt.month == 1, "Period"]
    ax1.set_xticks(inicio_anio.index, inicio_anio.dt.year)
    ax1.legend(handles=[bar_plot, line_plot[0]], frameon=False)
    return {"g064_pib_mexico_borrador": fig}
