# -*- coding: utf-8 -*-
"""
Created on Tue Feb 20 10:48:57 2024

@author: hecto
"""

import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np

EUA=pd.read_csv("EUA10.csv")
UK=pd.read_csv("UK10.csv")
JAP=pd.read_csv("JAP10.csv")
ALE=pd.read_csv("ALE10.csv")
MX=pd.read_csv("MX10.csv")

EUA["Fecha"]=EUA["Fecha"].str.replace('.', '/')
UK["Fecha"]=UK["Fecha"].str.replace('.', '/')
JAP["Fecha"]=JAP["Fecha"].str.replace('.', '/')
ALE["Fecha"]=ALE["Fecha"].str.replace('.', '/')
MX["Fecha"]=MX["Fecha"].str.replace('.', '/')

df_merged = pd.merge(EUA, UK, on="Fecha", how="inner", suffixes=('_EUA', '_UK'))

# Merge sucesivos con JAP, ALE, y MX
df_merged = pd.merge(df_merged, JAP, on="Fecha", how="inner", suffixes=('', '_JAP'))
df_merged = pd.merge(df_merged, ALE, on="Fecha", how="inner", suffixes=('', '_ALE'))
df_merged = pd.merge(df_merged, MX, on="Fecha", how="inner", suffixes=('', '_MX'))
df_merged['Fecha'] = pd.to_datetime(df_merged['Fecha'])

# Ordenar las fechas en orden descendente
A = df_merged.sort_values(by='Fecha', ascending=False)
plt.figure(figsize=(10, 6)) # Puede ajustar el tamaño de la figura según sea necesario
A = A[A['Fecha'] >= pd.to_datetime('2020-01-01')]

plt.figure(figsize=(10, 6)) # Puede ajustar el tamaño de la figura según sea necesario

plt.plot(A["Fecha"], A["EUA"], label="Estados Unidos de América", color="#9ACD32", linewidth=1.5)
plt.plot(A["Fecha"], A["UK"], label="Reino Unido", color="#FF6347", linewidth=1.5)
plt.plot(A["Fecha"], A["JAP"], label="Japón", color="#17BECF", linewidth=1.5)
plt.plot(A["Fecha"], A["ALE"], label="Alemania", color="#FFD700", linewidth=1.5)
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
ax.set_xlim([pd.to_datetime('2020-01-01'), A["Fecha"].max()])

# Rotar las etiquetas de fecha para mejor legibilidad
plt.xticks(rotation=45)
plt.savefig('Bonos a 10 años mundial.png',dpi=600)

plt.show() # Mostrar el gráfico

