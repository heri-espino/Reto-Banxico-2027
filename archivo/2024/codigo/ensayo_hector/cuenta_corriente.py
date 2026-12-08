# -*- coding: utf-8 -*-
"""
Created on Sat Dec 23 13:19:03 2023

@author: hecto
"""

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

 

CUENTAC = pd.read_csv('CUENTACORRIENTE.csv')

CUENTAC= pd.DataFrame(CUENTAC)
x = [str(i) for i in range(len(CUENTAC))]

y = CUENTAC['CC'].values

y1= CUENTAC['MP'].values

y2 = CUENTAC['MNP'].values

y3 = CUENTAC['BAP'].values

y4 = CUENTAC['S'].values

y5 = CUENTAC['IP'].values

y6 = CUENTAC['IS'].values

# Crear arreglos para valores positivos y negativos

y1_pos = np.maximum(0, y1)

y1_neg = np.minimum(0, y1)

 

y2_pos = np.maximum(0, y2)

y2_neg = np.minimum(0, y2)

 

y3_pos = np.maximum(0, y3)

y3_neg = np.minimum(0, y3)

 

y4_pos = np.maximum(0, y4)

y4_neg = np.minimum(0, y4)

 

y5_pos = np.maximum(0, y5)

y5_neg = np.minimum(0, y5)

 
y6_pos = np.maximum(0, y6)

y6_neg = np.minimum(0, y6)

 


# Ancho de las barras

ancho_barras = 0.4

# Cambiar la paleta de colores

colores = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b',"black"]

 

# Plot barras en forma apilada
plt.figure(figsize=(12, 6))
plt.axhline(0, color='black',alpha=0.5)
plt.plot(x, y, color=colores[6], marker="o", markersize=3, label='Cuenta corriente')

bar1=plt.bar(x, y1_pos, color=colores[0], width=ancho_barras,label="")

bar2=plt.bar(x, y1_neg, color=colores[0], width=ancho_barras)

 

bar3=plt.bar(x, y2_pos, bottom=y1_pos, color=colores[1], width=ancho_barras,label="Mercancías petroleras")

bar4=plt.bar(x, y2_neg, bottom=y1_neg, color=colores[1], width=ancho_barras)

 

bar5=plt.bar(x, y3_pos, bottom=y1_pos + y2_pos, color=colores[2], width=ancho_barras,label="Mercancías no petroleras")

bar6=plt.bar(x, y3_neg, bottom=y1_neg + y2_neg, color=colores[2], width=ancho_barras)

 

bar7=plt.bar(x, y4_pos, bottom=y1_pos + y2_pos + y3_pos, color=colores[3], width=ancho_barras,label="Bienes adquiridos en puertos")

bar8=plt.bar(x, y4_neg, bottom=y1_neg + y2_neg + y3_neg, color=colores[3], width=ancho_barras)

 

bar9=plt.bar(x, y5_pos, bottom=y1_pos + y2_pos + y3_pos + y4_pos, color=colores[4], width=ancho_barras,label="Ingreso primario")

bar10=plt.bar(x, y5_neg, bottom=y1_neg + y2_neg + y3_neg + y4_neg, color=colores[4], width=ancho_barras)

 
bar11=plt.bar(x, y6_pos, bottom=y1_pos + y2_pos + y3_pos + y4_pos+ y5_pos, color=colores[5], width=ancho_barras,label="Ingreso secundario")

bar12=plt.bar(x, y6_neg, bottom=y1_neg + y2_neg + y3_neg + y4_neg+ y5_pos, color=colores[5], width=ancho_barras)

 

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

x1=CUENTAC['TRIMESTRE']
x_ticks=CUENTAC.index
plt.xticks(x,x1)

x =  [
    'I', 'II', 'III\n2017     ', 'IV',
    'I', 'II', 'III\n2018     ', 'IV',
    'I', 'II', 'III\n2019     ', 'IV',
    'I', 'II', 'III\n2020     ', 'IV',
    'I', 'II', 'III\n2021     ', 'IV',
    'I', 'II', 'III\n2022     ', 'IV',
    'I', 'II', 'III\n2023     '
]

plt.xticks(np.arange(len(x)), x)

plt.legend(frameon=False)




# Muestra el gráfico
plt.savefig('Cuenta Corriente.png', dpi=300)
plt.show()