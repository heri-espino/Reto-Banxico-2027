"""Versiones Python de los modelos de inflación subyacente del ensayo."""

import pandas as pd
import statsmodels.api as sm

from retobanxico import DATOS_2024
from retobanxico.extraccion_datos import leer_serie_mensual


def cargar_inflacion_subyacente(datos=DATOS_2024, *, para_phillips=False):
    """Alinea inflación de México y EUA e incorpora las series de Phillips al pedirlas."""
    fuente = datos / "ensayo_hector"
    series = [
        leer_serie_mensual(fuente / "inflacion_subyacente_mexico.csv", "Sub"),
        leer_serie_mensual(fuente / "inflacion_eua_modelos.csv", "EUA"),
    ]
    if para_phillips:
        series.extend(
            [
                leer_serie_mensual(fuente / "fix.csv", "FIX", promedio_diario=True),
                leer_serie_mensual(
                    fuente / "expectativas_de_inflacion_subyacente.csv", "Exp"
                ),
            ]
        )
    return pd.concat(series, axis=1, join="inner")


def ajustar_phillips(series):
    """Ajusta la curva de Phillips por MCO con los regresores del ensayo."""
    tabla = series.assign(
        SubLag=series["Sub"].shift(1),
        Suma=series["FIX"].shift(1) + series["EUA"].shift(1),
    ).dropna()
    return sm.OLS(tabla["Sub"], tabla[["SubLag", "Exp", "Suma"]]).fit()


def ajustar_sarimax(series):
    """Ajusta la especificación (2, 1, 0) con inflación de EUA como exógena."""
    tabla = series[["Sub", "EUA"]].dropna()
    modelo = sm.tsa.SARIMAX(tabla["Sub"], exog=tabla["EUA"], trend="c", order=(2, 1, 0))
    return modelo.fit(method="powell", disp=False)
