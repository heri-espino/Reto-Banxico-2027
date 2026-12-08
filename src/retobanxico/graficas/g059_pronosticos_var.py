"""Pronósticos y diagnósticos del VAR, a partir de la celda 123 del consolidado."""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024
from retobanxico.modelos import ajustar_var, cargar_series_var, intervalos_var

PRINCIPAL = "g059_pronosticos_var"
BANDAS = (0.01, 0.025, 0.05, 0.1)
VARIABLES = {
    "Inflación": (
        "g059_var_inflacion_mexico",
        ("lightsteelblue", "royalblue", "blue", "darkblue"),
    ),
    "TIIE": ("g059_var_tiie", ("lightgreen", "limegreen", "green", "darkgreen")),
    "IGAE": ("g059_var_igae", ("peachpuff", "coral", "orangered", "darkred")),
    "Expectativas": (
        "g059_var_expectativas",
        ("violet", "magenta", "purple", "indigo"),
    ),
    "Inflación EE.UU.": (
        "g059_var_inflacion_eua",
        ("grey", "darkgrey", "silver", "lightgrey"),
    ),
}
IMPULSO = "g059_var_impulso_respuesta"
ACUMULADAS = "g059_var_impulso_respuesta_acumulada"
VARIANZA = "g059_var_descomposicion_varianza"
SALIDAS = (
    PRINCIPAL,
    *(nombre for nombre, _ in VARIABLES.values()),
    IMPULSO,
    ACUMULADAS,
    VARIANZA,
)


def _grafica_pronostico(serie, intervalos, colores):
    """Dibuja la serie observada y los cuatro intervalos del VAR."""
    variable = serie.name
    ultimo = serie.index[-1]
    pronostico = f"Forecast_{variable}"

    valores = intervalos[[pronostico]].copy()
    for alfa in BANDAS:
        for limite in ("Lower", "Upper"):
            columna = f"{limite}_CI_{alfa}_{variable}"
            valores[columna] = intervalos[columna]
    valores.loc[ultimo] = serie.iloc[-1]
    valores = valores.sort_index()

    fig, ax = plt.subplots(figsize=(10, 6))
    if variable == "Inflación":
        ax.axhline(
            3, color="midnightblue", linewidth=1, linestyle="--", label="Objetivo"
        )
    ax.plot(serie.index, serie.to_numpy(), color="black", linewidth=2)
    ax.plot(
        valores.index,
        valores[pronostico],
        color="black",
        linestyle="--",
        linewidth=3,
        label="Pronóstico",
    )
    for alfa, color in zip(BANDAS, colores, strict=True):
        ax.fill_between(
            valores.index,
            valores[f"Lower_CI_{alfa}_{variable}"],
            valores[f"Upper_CI_{alfa}_{variable}"],
            color=color,
            alpha=0.5 if alfa == 0.01 else 0.2,
            label=f"{100 * (1 - alfa):g}%",
        )
    ax.set_xlim(serie.index[0], valores.index[-1])
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    return fig


def crear(datos=DATOS_2024):
    """Ajusta el VAR una vez y devuelve el conjunto de gráficos del modelo."""
    series = cargar_series_var(datos)
    resultado = ajustar_var(series)
    intervalos = intervalos_var(resultado)
    intervalos.index = pd.period_range(
        series.index[-1] + 1, periods=len(intervalos), freq="M"
    ).to_timestamp()
    series = series.to_timestamp()

    principal = resultado.plot_forecast(10)
    principal.set_size_inches(10, 10)
    for ax in principal.axes:
        if ax.get_legend():
            ax.get_legend().remove()
    principal.tight_layout()

    figuras = {PRINCIPAL: principal}
    for variable, (nombre, colores) in VARIABLES.items():
        figuras[nombre] = _grafica_pronostico(series[variable], intervalos, colores)

    respuesta = resultado.irf(10)
    figuras[IMPULSO] = respuesta.plot(orth=False, figsize=(14, 12))
    figuras[ACUMULADAS] = respuesta.plot_cum_effects(orth=False, figsize=(14, 12))
    varianza = resultado.fevd(20).plot(figsize=(10, 20))
    varianza.suptitle("")
    varianza.subplots_adjust(hspace=0.5)
    for ax in varianza.axes:
        if ax.get_legend():
            ax.get_legend().remove()
    figuras[VARIANZA] = varianza
    return figuras
