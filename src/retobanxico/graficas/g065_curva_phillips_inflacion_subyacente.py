"""Ajuste e intervalo de confianza de la curva de Phillips del ensayo."""

import matplotlib.pyplot as plt

from retobanxico import DATOS_2024
from retobanxico.modelos import ajustar_phillips, cargar_inflacion_subyacente


def crear(datos=DATOS_2024):
    """Grafica la inflación subyacente observada y el ajuste por MCO."""
    series = cargar_inflacion_subyacente(datos, para_phillips=True)
    resultado = ajustar_phillips(series)
    prediccion = resultado.get_prediction().summary_frame()
    fechas = prediccion.index.to_timestamp()

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(
        fechas,
        series.loc[prediccion.index, "Sub"],
        color="black",
        label="Observaciones",
    )
    ax.plot(fechas, prediccion["mean"], color="red", label="Ajuste")
    ax.fill_between(
        fechas,
        prediccion["mean_ci_lower"],
        prediccion["mean_ci_upper"],
        color="gray",
        alpha=0.2,
        label="Intervalo de confianza del 95 %",
    )
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    return {"g065_curva_phillips_inflacion_subyacente": fig}
