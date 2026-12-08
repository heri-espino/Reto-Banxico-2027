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
plt.plot(df["Fecha"],df["Total"],label="Total",color="red")
plt.plot(df["Fecha"],df["Maquinaria y equipo total"],label="Maquinaria y equipo total",color="blue")
plt.plot(df["Fecha"],df["Construcción"] ,label="Construcción",color="green")
plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Indicador de inversion.png', dpi=600)
plt.show()
