"""Preparación temporal de series de los CSV históricos."""

from pathlib import Path

import pandas as pd


def leer_serie_mensual(
    ruta: Path, columna: str, *, promedio_diario: bool = False
) -> pd.Series:
    """Lee una columna con fecha y devuelve una serie con índice mensual."""
    tabla = pd.read_csv(ruta, usecols=["Fecha", columna])
    fechas = pd.to_datetime(tabla.pop("Fecha"), format="mixed")
    serie = tabla[columna].set_axis(fechas)
    if promedio_diario:
        serie = serie.resample("ME").mean()
    return serie.set_axis(serie.index.to_period("M")).sort_index()
