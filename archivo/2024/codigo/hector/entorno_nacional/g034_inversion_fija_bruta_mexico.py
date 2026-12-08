# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 17:45:25 2024

@author: hecto
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import matplotlib.dates as mdates
df = pd.read_csv("Indicador de inversion.csv", encoding='ISO-8859-1')

# Converting dates
df["Fecha"] = pd.to_datetime(df['Fecha'], format='%d/%m/%Y')

# Filtering to keep only data from 2021 onwards
plt.figure(figsize=(10, 6))
plt.plot(df["Fecha"],df["Total"],label="Total",color="black",linewidth=3)
plt.plot(df["Fecha"],df["Maquinaria y equipo total"],label="Maquinaria y equipo total",color="red",linestyle="--")
plt.plot(df["Fecha"],df["Construcción"] ,label="Construcción",color="orange",marker=".")
start_date = pd.to_datetime("2017-01-01")
end_date = pd.to_datetime("2023-11-01")
plt.gca().set_xlim([start_date, end_date])
plt.legend(frameon=False)
x_lim = plt.xlim()  # Obtener los límites actuales del eje X
y_lim = plt.ylim()  # Obtener los límites actuales del eje Y
plt.text(x_lim[1]-10, y_lim[0]+0.5, 'Noviembre', horizontalalignment='right', verticalalignment='bottom')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Indicador de inversion.png', dpi=600)
plt.show()
