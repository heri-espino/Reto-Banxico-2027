# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 14:01:46 2024

@author: hecto
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import matplotlib.dates as mdates
df = pd.read_csv("Indicador de consumo.csv", encoding='ISO-8859-1')

# Converting dates
df["Fecha"] = pd.to_datetime(df['Fecha'], format='%d/%m/%Y')

# Filtering to keep only data from 2021 onwards
plt.figure(figsize=(10, 6))
plt.plot(df["Fecha"],df["Total"],label="Total",color="red")
plt.plot(df["Fecha"],df["Bienes totales 2/"],label="Bienes totales 1/",color="blue")
plt.plot(df["Fecha"],df["Servicios nacionales"], label="Servicios nacionales",color="green")
plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Indicador de consumo.png', dpi=600)
plt.show()
