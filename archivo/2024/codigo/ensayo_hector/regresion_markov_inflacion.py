# -*- coding: utf-8 -*-
"""
Created on Fri Feb 23 21:04:29 2024

@author: hecto
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt

# Cargando datos y preparando la serie de inflación
INT = pd.read_csv("Inflacion mensual.csv")
INT = INT["Inflacion"]
INT = INT.iloc[len(INT)-23*12:len(INT)]
INT = INT.dropna().reset_index(drop=True)

# Ajustar el modelo de Regresión Markov
mod = sm.tsa.MarkovRegression(INT, k_regimes=2, order=9, trend='c', switching_variance=True)
res = mod.fit()

# Ajustar el modelo
res = mod.fit()
print(res.summary())


print(res.expected_durations)
res.params
# Analyze the estimated probabilities for each regime
regime_probabilities = res.smoothed_marginal_probabilities
plt.figure(figsize=(14, 7))
plt.plot(regime_probabilities[1])


# Configuración del gráfico
plt.figure(figsize=(14, 7))

# Graficar la serie de inflación
plt.plot(INT.index, INT, label='Inflación General', color='blue')

# Graficar el fondo gris para los periodos en el estado 0
for i in range(len(INT)):
    if regime_probabilities[1][i] > 0.5:  # Si la probabilidad de estar en el estado 0 es > 50%
        plt.axvspan(i, i+1, color='grey', alpha=0.3)

# Añadir leyendas y etiquetas
plt.title('Inflación Mensual y Régimen Estimado')
plt.xlabel('Meses desde inicio de la serie')
plt.ylabel('Inflación')
plt.legend()
plt.show()