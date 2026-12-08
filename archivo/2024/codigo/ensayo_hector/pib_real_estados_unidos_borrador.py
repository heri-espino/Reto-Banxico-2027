# -*- coding: utf-8 -*-
"""
Created on Thu Dec 21 11:36:46 2023

@author: pablo
"""
import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

 

PIBC = pd.read_csv('MAC.csv')

PIBC = pd.DataFrame(PIBC)

PIBC

# Supongamos que PIBR, INVR, INVNR, CONSUMO, INVENT, EXPN y GASTOP son listas con 19 datos cada una

PIBR = list(PIBC['Total'].values)

INVR = list(PIBC['InversionR'].values)

INVNR = list(PIBC['InversionNR'].values)

CONSUMO = list(PIBC['ConsumoP'].values)

INVENT = list(PIBC['Inventarios'].values)

EXPN = list(PIBC['ExportacionesN'].values)

GASTOP = list(PIBC['GastoP'].values)

 

x =  [
    'I', 'II', 'III\n2019', 'IV',
    'I', 'II', 'III\n2020', 'IV',
    'I', 'II', 'III\n2021', 'IV',
    'I', 'II', 'III\n2022', 'IV',
    'I', 'II', 'III\n2023'
]

x = [str(i) for i in range(0, 19)]

y1 = PIBC['ConsumoP'].values

y2 = PIBC['InversionR'].values

y3 = PIBC['InversionNR'].values

y4 = PIBC['Inventarios'].values

y5 = PIBC['ExportacionesN'].values

y6 = PIBC['GastoP'].values

 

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

y=np.array(PIBR)

# Ancho de las barras

ancho_barras = 0.4

# Cambiar la paleta de colores

colores_originales = ['#FF0000', '#0000FF', '#008000', '#FFD700', '#ADD8E6', '#800080', '#000000']


colores = [f'#{max(0, int(color[1:3], 16) - 50):02X}{max(0, int(color[3:5], 16) - 50):02X}{max(0, int(color[5:], 16) - 50):02X}' for color in colores_originales]


 

# Plot barras en forma apilada
plt.figure(figsize=(10, 6))
plt.axhline(0, color='black',alpha=0.5)
plt.plot(x, y, color=colores[6], marker="o", markersize=3, label='PIB real')

bar1=plt.bar(x, y1_pos, color=colores[0], width=ancho_barras,label="Consumo privado")

bar2=plt.bar(x, y1_neg, color=colores[0], width=ancho_barras)

 

bar3=plt.bar(x, y2_pos, bottom=y1_pos, color=colores[1], width=ancho_barras,label="Inversión residencial")

bar4=plt.bar(x, y2_neg, bottom=y1_neg, color=colores[1], width=ancho_barras)

 

bar5=plt.bar(x, y3_pos, bottom=y1_pos + y2_pos, color=colores[2], width=ancho_barras,label="Inversión no residencial")

bar6=plt.bar(x, y3_neg, bottom=y1_neg + y2_neg, color=colores[2], width=ancho_barras)

 

bar7=plt.bar(x, y4_pos, bottom=y1_pos + y2_pos + y3_pos, color=colores[3], width=ancho_barras,label="Inventarios")

bar8=plt.bar(x, y4_neg, bottom=y1_neg + y2_neg + y3_neg, color=colores[3], width=ancho_barras)

 

bar9=plt.bar(x, y5_pos, bottom=y1_pos + y2_pos + y3_pos + y4_pos, color=colores[4], width=ancho_barras,label="Exportaciones netas")

bar10=plt.bar(x, y5_neg, bottom=y1_neg + y2_neg + y3_neg + y4_neg, color=colores[4], width=ancho_barras)

 

bar11=plt.bar(x, y6_pos, bottom=y1_pos + y2_pos + y3_pos + y4_pos + y5_pos, color=colores[5], width=ancho_barras,label="Gasto público")

bar12=plt.bar(x, y6_neg, bottom=y1_neg + y2_neg + y3_neg + y4_neg + y5_neg, color=colores[5], width=ancho_barras)

bar1[5].set_color('grey')
bar2[5].set_color('grey')
bar3[5].set_color('grey')
bar4[5].set_color('grey')
bar5[5].set_color('grey')
bar6[5].set_color('grey')
bar8[5].set_color('grey')
bar9[5].set_color('grey')
bar10[5].set_color('grey')
bar11[5].set_color('grey')
bar12[5].set_color('grey')

bar1[6].set_color('grey')
bar2[6].set_color('grey')
bar3[6].set_color('grey')
bar4[6].set_color('grey')
bar5[6].set_color('grey')
bar6[6].set_color('grey')
bar8[6].set_color('grey')
bar9[6].set_color('grey')
bar10[6].set_color('grey')
bar11[6].set_color('grey')
bar12[6].set_color('grey')




plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
# Configuración del gráfico

plt.xlabel("  ")
plt.ylabel(" ")
plt.ylim(-2, 5)
plt.legend(frameon=False)
plt.title(" ")

value1=y[5]
value2=y[6]
plt.text(5.9, max(value1, -2) + 0.1, str(value1), ha='center', va='bottom')
plt.text(5, min(value2, 4.5) + 0.1, str(value2), ha='center', va='bottom')
plt.text(16, -1.5, 'III Trim.', ha='center', va='bottom')
plt.plot([5.75,6.25], [4.7, 4.35], color='white',linewidth=5)
plt.plot([5.75,6.25], [4.8, 4.45], color='blue',linewidth=2)
plt.plot([5.75,6.25], [4.6, 4.25], color='blue',linewidth=2)

plt.plot([4.75,5.25], [-1.5, -1.75], color='white',linewidth=5)
plt.plot([4.75,5.25], [-1.6, -1.85], color='blue',linewidth=2)
plt.plot([4.75,5.25], [-1.4, -1.65], color='blue',linewidth=2)

nuevas_etiquetas =  [
    'I\n2019', 'II', 'III', 'IV',
    'I\n2020', 'II', 'III', 'IV',
    'I\n2021', 'II', 'III', 'IV',
    'I\n2022', 'II', 'III', 'IV',
    'I\n2023', 'II', 'III'
]
plt.xticks(np.arange(len(nuevas_etiquetas)), nuevas_etiquetas)
 

# Muestra el gráfico
plt.savefig('PIB real EUA.png', dpi=300)
plt.show()