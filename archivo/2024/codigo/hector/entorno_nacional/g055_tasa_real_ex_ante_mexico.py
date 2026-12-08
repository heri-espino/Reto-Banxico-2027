# -*- coding: utf-8 -*-
"""
Created on Fri Mar  1 19:08:47 2024

@author: hecto
"""
import statsmodels.api as sm
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np

# Cargar el dataset
EX = pd.read_csv('Tasa exante.csv', encoding='ISO-8859-1')

# Convertir la columna 'Fecha' a datetime especificando el formato día/mes/año
EX['Fecha'] = pd.to_datetime(EX['Fecha'], format='%d/%m/%Y')
EX.set_index('Fecha', inplace=True)

# Crear la figura y el eje
fig, ax = plt.subplots(figsize=(10, 6))

p = 2.6
# Graficar los datos
ax.plot(EX["Tasa real ex-ante de corto plazo"], color="red",label="Tasa real ex-ante de corto plazo")
ax.axhline(y=p, linestyle="--", color="black",label="Tasa neutral de corto plazo en el largo plazo 1/")
ax.fill_between(EX.index, EX['Límite inferior'], EX['Límite superior'], color='grey', alpha=0.2, edgecolor=None, label="Intervalo de la tasa neutral de corto plazo en el largo plazo")

# Configurar el formato del eje x para mostrar cada dos años
ax.xaxis.set_major_locator(mdates.YearLocator(base=2))  # base=2 para cada dos años
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))

# Establecer los límites del eje x para comenzar en la fecha inicial y terminar en la fecha final
ax.set_xlim(EX.index.min(), EX.index.max())
start_date = pd.to_datetime("2017-01-01")
end_date = pd.to_datetime("2024-02-28")
plt.text(end_date,-1.2, 'Febrero', horizontalalignment='right', verticalalignment='bottom')

# Rotar las fechas para mejor lectura
plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Tasa ex-ante.png', dpi=300)
plt.show()