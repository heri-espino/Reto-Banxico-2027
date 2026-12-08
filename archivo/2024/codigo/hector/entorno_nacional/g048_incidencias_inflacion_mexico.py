# -*- coding: utf-8 -*-
"""
Created on Fri Mar  1 19:44:12 2024

@author: hecto
"""

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

 

INC = pd.read_csv('Inidencias.csv', encoding='ISO-8859-1')


# Supongamos que PIBR, INVR, INVNR, CONSUMO, INVENT, EXPN y GASTOP son listas con 19 datos cada una

INCP = list(INC['INPC'].values)

MER = list(INC['Mercancías'].values)

SER = list(INC['Servicios'].values)

NS = list(INC['No subyacente'].values)



x =  [
    'I', 'II', 'III\n2019', 'IV',
    'I', 'II', 'III\n2020', 'IV',
    'I', 'II', 'III\n2021', 'IV',
    'I', 'II', 'III\n2022', 'IV',
    'I', 'II', 'III\n2023', 'IV'
]

x = [str(i) for i in range(0, len(NS))]

y1 = MER

y2 = SER

y3 = NS



 

# Crear arreglos para valores positivos y negativos

y1_pos = np.maximum(0, y1)

y1_neg = np.minimum(0, y1)

 

y2_pos = np.maximum(0, y2)

y2_neg = np.minimum(0, y2)

 

y3_pos = np.maximum(0, y3)

y3_neg = np.minimum(0, y3)

 

y=np.array(INCP)

# Ancho de las barras

ancho_barras = 0.85

# Cambiar la paleta de colores

colores_originales = ['maroon', 'chocolate','orange', '#FFD700', '#ADD8E6', '#800080', '#000000']


colores = colores_originales


 

# Plot barras en forma apilada
plt.figure(figsize=(10, 6))
plt.axhline(0, color='black',linewidth=1)
plt.plot(x, y, color=colores[6], marker="o", markersize=5, label='INPC')

bar1=plt.bar(x, y1_pos, color=colores[0], width=ancho_barras,label="Mercancías")

bar2=plt.bar(x, y1_neg, color=colores[0], width=ancho_barras)

 

bar3=plt.bar(x, y2_pos, bottom=y1_pos, color=colores[1], width=ancho_barras,label="Servicios")

bar4=plt.bar(x, y2_neg, bottom=y1_neg, color=colores[1], width=ancho_barras)

 

bar5=plt.bar(x, y3_pos, bottom=y1_pos + y2_pos, color=colores[2], width=ancho_barras,label="No subyacente")

bar6=plt.bar(x, y3_neg, bottom=y1_neg + y2_neg, color=colores[2], width=ancho_barras)

plt.xlim(xmin=-1,xmax=62)



plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
# Configuración del gráfico

plt.xlabel("  ")
plt.ylabel(" ")
plt.legend(frameon=False)
plt.title(" ")

nuevas_etiquetas =[
 'E\n2019', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2020', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2021', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2022', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2023', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2024', ' ',]


plt.xticks(np.arange(len(nuevas_etiquetas)), nuevas_etiquetas)
 

# Muestra el gráfico
plt.savefig('Incidencias.png', dpi=600)
plt.show()