# -*- coding: utf-8 -*-
"""
Created on Sat Dec 23 14:32:53 2023

@author: hecto
"""

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
#### Tipo de cambio dolar/peso
DOL = pd.read_csv('TIPODECAMBIO.csv')
DOL['FECHA'] = pd.to_datetime(DOL['FECHA'], format='%d/%m/%Y')  # Asegúrate de que la columna de fecha sea de tipo datetime
DOL['MA100'] = DOL['FIX'].rolling(window=100).mean()
DOL['MA50'] = DOL['FIX'].rolling(window=50).mean()

# Configura la figura y el eje
fig, ax = plt.subplots(figsize=(10, 6))

# Graficar los datos originales y las medias móviles
ax.plot(DOL['FECHA'], DOL['FIX'], label='Tipo de cambio', color="green")
ax.plot(DOL['FECHA'], DOL['MA100'], label='Media móvil de 100 días', linestyle="--", color="orange")
ax.plot(DOL['FECHA'], DOL['MA50'], label='Media móvil de 50 días', linestyle="--", color="midnightblue")
start_date = pd.to_datetime("2020-01-01")
end_date = pd.to_datetime("2024-03-13")
plt.gca().set_xlim([start_date, end_date])
ax.text(end_date,16.3, 'Marzo', horizontalalignment='right', verticalalignment='bottom')


# Configura el formato del eje x para mostrar solo los años
ax.xaxis.set_major_locator(plt.MaxNLocator(nbins=len(DOL['FECHA'].dt.year.unique())))

# Mostrar la leyenda y configurar el gráfico
ax.legend(frameon=False)
ax.set_xlim(DOL['FECHA'].iloc[100], DOL['FECHA'].iloc[-1] + pd.DateOffset(days=25))  # Ajustar los límites del eje x

# Oculta los bordes superior e derecho del gráfico

# Mostrar el gráfico

date_format = mdates.DateFormatter("%Y")
ax.xaxis.set_major_formatter(date_format)
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.savefig('USDMXN.png', dpi=600)
plt.show()


DOL=DOL.iloc[1461:]


min(DOL["FIX"])
max(DOL["FIX"])




