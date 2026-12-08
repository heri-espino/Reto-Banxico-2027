"""Modelo de componentes no observados de la gráfica 25."""

import statsmodels.api as sm


def ajustar_brecha(serie):
    """Ajusta un nivel local y un ciclo amortiguado estocástico a la serie."""
    modelo = sm.tsa.UnobservedComponents(
        serie.reset_index(drop=True),
        "local level",
        cycle=True,
        damped_cycle=True,
        stochastic_cycle=True,
    )
    return modelo.fit(disp=False)
