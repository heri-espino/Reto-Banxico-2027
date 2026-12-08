# -*- coding: utf-8 -*-
"""
Created on Sat Dec 23 14:56:36 2023

@author: hecto
"""




import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

# Leer el archivo CSV
EMERG = pd.read_csv('EMERG.csv',encoding='ISO-8859-1')

# Extraer las columnas de interés
JUN = EMERG['JUNIO']
ULT = EMERG['ULTIMODATO']
OBJ = EMERG['OBJETIVO']
x = EMERG['Pais']


# Ancho de las barras
bar_width = 0.35

# Configurar las posiciones de las barras
r1 = np.arange(len(x))
r2 = [x + bar_width for x in r1]
plt.figure(figsize=(10, 8))
# Crear el gráfico de barras agrupadas
plt.bar(r1, JUN, color='grey', width=bar_width, edgecolor='white', label='Septiembre de 2023')
plt.bar(r2, ULT, color='black', width=bar_width, edgecolor='white', label='Último dato disponible')
plt.scatter(x,OBJ,color="red",marker="p",label="Objetivo de inflación")
# Configurar las etiquetas del eje x y añadir leyenda
plt.xlabel('Países', fontweight='bold', fontsize=15)
plt.xticks([r + bar_width/2 for r in range(len(x))], x, rotation=90)
plt.axhline(0, linestyle="solid", alpha=0.5, color="black")
plt.legend(frameon=False)

# Establecer límites en el eje y
plt.ylim(-2, 20)


plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Inflación emergentes.png', dpi=300)
plt.xlabel(" ")
plt.show()




