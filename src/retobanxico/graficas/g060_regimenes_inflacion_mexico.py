"""Serie y probabilidades de régimen, a partir de la celda 125 del consolidado."""

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

from retobanxico import DATOS_2024
from retobanxico.modelos import ajustar_regimenes

SALIDAS = ("g060_regimenes_inflacion_mexico", "g060_probabilidades_regimen")


def crear(datos=DATOS_2024):
    """Reproduce la regresión de Markov para la inflación general de México."""
    tabla = pd.read_csv(
        datos / "consolidado" / "inflacion_mensual_interanual_ms_var.csv",
        parse_dates=["Fecha"],
        date_format="%d/%m/%Y",
    )
    inflacion = tabla.set_index("Fecha")["Inflacion I"].dropna().tail(25 * 12)
    inflacion.index = pd.DatetimeIndex(inflacion.index, freq="infer")
    resultado = ajustar_regimenes(inflacion)
    probabilidad = resultado.smoothed_marginal_probabilities[0]

    fig_probabilidad, ax_probabilidad = plt.subplots(figsize=(10, 6))
    ax_probabilidad.plot(probabilidad, color="black")

    fig_inflacion, ax_inflacion = plt.subplots(figsize=(10, 6))
    ax_inflacion.plot(inflacion, color="red")
    fechas = inflacion.index
    for inicio, fin, valor in zip(
        fechas[:-1], fechas[1:], probabilidad.iloc[:-1], strict=True
    ):
        if valor > 0.5:
            ax_inflacion.axvspan(inicio, fin, color="lightgrey", alpha=0.99)
    ax_inflacion.legend(
        handles=[
            Patch(color="lightgrey", label="Régimen 0"),
            Patch(color="red", label="Inflación general"),
        ],
        frameon=False,
    )
    for ax in (ax_probabilidad, ax_inflacion):
        ax.set_xlim(pd.Timestamp("2001-01-01"), fechas[-1])
        ax.spines[["top", "right"]].set_visible(False)
    return {SALIDAS[0]: fig_inflacion, SALIDAS[1]: fig_probabilidad}
