# -*- coding: utf-8 -*-
"""
Created on Sun Feb 25 18:49:24 2024

@author: hecto
"""


import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
EUA = pd.read_csv("EUA10corr.csv", encoding='ISO-8859-1')
MX = pd.read_csv("MX10corr.csv", encoding='ISO-8859-1')

# Reemplazar puntos por barras en las fechas
EUA["Fecha"] = EUA["Fecha"].str.replace('.', '/')
MX["Fecha"] = MX["Fecha"].str.replace('.', '/')

# Fusionar los DataFrames en base a la columna 'Fecha'
df_merged = pd.merge(EUA, MX, on="Fecha", how="inner", suffixes=('_EUA', '_MX'))

# Convertir la columna 'Fecha' a tipo datetime
# Asegúrate de reemplazar '%d/%m/%Y' con el formato correcto de tus fechas
df_merged['Fecha'] = pd.to_datetime(df_merged['Fecha'], format='%d/%m/%Y')
# Ordenar las fechas en orden descendente
A = df_merged.sort_values(by='Fecha', ascending=True)
plt.figure(figsize=(10, 6)) # Puede ajustar el tamaño de la figura según sea necesario
A = A[A['Fecha'] >= pd.to_datetime('2006-01-01')]
A = A[(A != 0).all(axis=1)]
plt.figure(figsize=(10, 6)) # Puede ajustar el tamaño de la figura según sea necesario

plt.plot(A["Fecha"], A["EUA"], label="EE.UU.", color="midnightblue", linewidth=1.5)
plt.plot(A["Fecha"], A["MX"], label="México", color="green", linewidth=3)
start_date = pd.to_datetime("2020-01-01")
end_date = pd.to_datetime("2024-03-13")
plt.gca().set_xlim([start_date, end_date])
plt.text(end_date,0.1, 'Marzo', horizontalalignment='right', verticalalignment='bottom')

plt.axhline(y=0, linewidth=0.5, color="black")
plt.legend(frameon=False)

ax = plt.gca() # Obtener el contexto actual del eje
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Configuración del formato de la fecha en el eje x
date_format = mdates.DateFormatter("%Y")
ax.xaxis.set_major_formatter(date_format)
ax.xaxis.set_major_locator(mdates.YearLocator())

# Establecer límites para el eje x
ax.set_xlim([pd.to_datetime('2018-01-01'), A["Fecha"].max()])
plt.savefig('Bonos a 10 años México.png',dpi=300)
plt.show()
# Mostrar el gráfico




datos_mx=A["MX"]
datos_us=A["EUA"]
ventana =  257*5
correlaciones = datos_mx.rolling(window=ventana).corr(datos_us)
plt.figure(figsize=(10, 6))
correlaciones.dropna()
plt.gca().set_xlim([pd.to_datetime('2014-01-01'), A["Fecha"].max()])
plt.ylim(ymin=0,ymax=1)
plt.plot(A["Fecha"][-len(correlaciones):], correlaciones,color="darkblue",marker="o",markersize=4)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.text(end_date,0.01, 'Marzo', horizontalalignment='right', verticalalignment='bottom')
plt.savefig('Correlacion EUA y MX.png',dpi=300)
plt.show()
