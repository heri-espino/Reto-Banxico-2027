"""Vector autorregresivo en niveles y pronósticos del análisis de 2024."""

import pandas as pd
from statsmodels.tsa.api import VAR

from retobanxico import DATOS_2024
from retobanxico.extraccion_datos import leer_serie_mensual


def cargar_series_var(datos=DATOS_2024):
    """Alinea las cinco series mensuales en el orden utilizado para el VAR."""
    fuente = datos / "consolidado"
    return pd.concat(
        {
            "IGAE": leer_serie_mensual(fuente / "igae_2.csv", "Total"),
            "TIIE": leer_serie_mensual(
                fuente / "tiie.csv", "Tasa", promedio_diario=True
            ),
            "Expectativas": leer_serie_mensual(
                fuente / "expectativas_especialistas.csv", "Valor"
            ),
            "Inflación": leer_serie_mensual(
                fuente / "inflacion_mensual_interanual.csv", "Inflacion I"
            ),
            "Inflación EE.UU.": leer_serie_mensual(fuente / "inflacion_eua.csv", "EUA"),
        },
        axis=1,
        join="inner",
    ).dropna()


def ajustar_var(series, *, max_rezagos=2):
    """Ajusta el VAR con un máximo de rezagos y selección por AIC."""
    return VAR(series).fit(maxlags=max_rezagos, ic="aic")


def intervalos_var(resultado, pasos=12, alfas=(0.1, 0.05, 0.025, 0.01)):
    """Devuelve el pronóstico y sus límites en columnas `Forecast`, `Lower_CI` y `Upper_CI`."""
    ultimos = (
        resultado.endog[-resultado.k_ar :] if resultado.k_ar else resultado.endog[:0]
    )
    pronostico = resultado.forecast(ultimos, steps=pasos)
    columnas = {
        f"Forecast_{variable}": valores
        for variable, valores in zip(resultado.names, pronostico.T, strict=True)
    }
    for alfa in alfas:
        _, inferior, superior = resultado.forecast_interval(
            ultimos, steps=pasos, alpha=alfa
        )
        for variable, valores in zip(resultado.names, inferior.T, strict=True):
            columnas[f"Lower_CI_{alfa}_{variable}"] = valores
        for variable, valores in zip(resultado.names, superior.T, strict=True):
            columnas[f"Upper_CI_{alfa}_{variable}"] = valores
    return pd.DataFrame(columnas)
