# -*- coding: utf-8 -*-
"""
Created on Fri Feb 23 21:04:29 2024

@author: hecto
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
# Cargando datos y preparando la serie de inflación
INT = pd.read_csv("Inflacion mensual interanual MS VAR.csv")
INT['Fecha'] = pd.to_datetime(INT['Fecha'], format='%d/%m/%Y')
INT.set_index('Fecha', inplace=True)
INT = INT.dropna()
INT = INT.iloc[len(INT)-25*12:len(INT)]

# Ajustar el modelo de Regresión Markov
mod = sm.tsa.MarkovRegression(INT["Inflacion I"], k_regimes=2, trend='c', switching_variance=True)
res = mod.fit()

# Imprimir el resumen del modelo
print(res.summary())

# Duraciones esperadas
print(res.expected_durations)

res.params
# Analyze the estimated probabilities for each regime
regime_probabilities = res.smoothed_marginal_probabilities
plt.figure(figsize=(10, 6))
plt.plot(regime_probabilities[0],color="black")
plt.xlim([pd.Timestamp('2001-01-01'), INT.index[-1]])



plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.savefig('Probabilidades regimen.png', dpi=300)
plt.figure(figsize=(10, 6))

# Graficar la serie de inflación
plt.plot(INT.index, INT["Inflacion I"], label='Inflación General', color='red')

# Graficar el fondo gris para los periodos en el estado 0
for i in range(len(INT.index) - 1):  # Detente en el penúltimo índice para evitar salirte de los límites
    if regime_probabilities[0][i] > 0.5:
        # Comprueba si estás en el último índice para evitar acceder a i + 1
        if i == len(INT.index) - 2:  # Si es el penúltimo índice
            plt.axvspan(INT.index[i], INT.index[i], color='lightgrey', alpha=0.99)  # Solo usa el índice actual
        else:
            plt.axvspan(INT.index[i], INT.index[i + 1], color='lightgrey', alpha=0.99)
 # Esto debería ser la última fecha en tu índice
plt.axvspan(INT.index[-2], INT.index[-1], color='lightgrey', alpha=0.99)
# Ahora, establece los límites del eje X
plt.xlim([pd.Timestamp('2001-01-01'), INT.index[-1]])
estado0_patch = mpatches.Patch(color='grey', label='Sₜ=0')
infpatch = mpatches.Patch(color='red', label='Inflación general')
# Añadir leyendas, incluyendo la del estado 0
plt.legend(handles=[estado0_patch,infpatch], frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Modelo de cambio de regimen.png', dpi=300)
plt.show()