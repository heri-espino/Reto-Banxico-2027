# -*- coding: utf-8 -*-
"""
Created on Mon Feb 19 11:54:19 2024

@author: hecto
"""


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

WEO = pd.read_csv('Pronosticos WEO.csv')

JUN = WEO['Mundial']
ULT = WEO['Avanzadas']
OBJ = WEO['Emergentes']
x = WEO['Periodo']

x[1] = "WEO de Octubre 2023\n                                          Pronóstico 2024"
x[3] = "WEO de Octubre 2023\n                                          Pronóstico 2025"

# Ancho de las barras
bar_width = 0.15

# Configurar las posiciones de las barras
r1 = np.arange(len(x))
r2 = [x + bar_width for x in r1]
r3 = [x + bar_width for x in r2]

plt.figure(figsize=(10, 8))

# Crear el gráfico de barras agrupadas
bars1 = plt.bar(r1, JUN, color='#6495ED', width=bar_width, edgecolor='white', label='Mundial')
bars2 = plt.bar(r2, ULT, color='#006400', width=bar_width, edgecolor='white', label='Avanzadas')
bars3 = plt.bar(r3, OBJ, color='#DC143C', width=bar_width, edgecolor='white', label='Emergentes')

# Añadir el valor encima de cada barra
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2.0, height, f'{height:.1f}', ha='center', va='bottom')

plt.ylim(ymax=5)
plt.xticks([r + bar_width for r in range(len(x))], x)
plt.axhline(0, linestyle="solid", alpha=0.5, color="black")
plt.legend(frameon=False)

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Pronósticos WEO.png', dpi=300)
plt.xlabel(" ")
plt.show()

