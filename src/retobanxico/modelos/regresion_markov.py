"""Regresión de Markov de dos estados para la inflación general."""

import statsmodels.api as sm


def ajustar_regimenes(inflacion):
    """Ajusta una constante y una varianza por régimen a la inflación."""
    modelo = sm.tsa.MarkovRegression(
        inflacion, k_regimes=2, trend="c", switching_variance=True
    )
    return modelo.fit(disp=False)
