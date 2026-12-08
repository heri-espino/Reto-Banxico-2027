"""Diagnóstico ACF/PACF de la serie que se utiliza en el SARIMAX del ensayo."""

import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

from retobanxico import DATOS_2024
from retobanxico.modelos import cargar_inflacion_subyacente


def crear(datos=DATOS_2024):
    """Grafica autocorrelaciones simples y parciales de la inflación subyacente."""
    serie = cargar_inflacion_subyacente(datos)["Sub"].dropna().iloc[1:]
    fig, (ax_acf, ax_pacf) = plt.subplots(1, 2, figsize=(15, 4))
    plot_acf(
        serie, lags=35, ax=ax_acf, title="Autocorrelación de la inflación subyacente"
    )
    plot_pacf(serie, lags=35, ax=ax_pacf, title="Autocorrelación parcial")
    return {"g066_sarimax_inflacion_subyacente": fig}
