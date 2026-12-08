# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 20:08:31 2024

@author: hecto
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import matplotlib.dates as mdates
df = pd.read_csv("Credito vigente a empresas.csv", encoding='ISO-8859-1')
df1 = pd.read_csv("Credito vigente consumo y vivienda.csv", encoding='ISO-8859-1')
# Converting dates
df["Fecha"] = pd.to_datetime(df['Fecha'], format='%d/%m/%Y')
df1["Fecha"] = pd.to_datetime(df['Fecha'], format='%d/%m/%Y')
# Filtering to keep only data from 2021 onwards
plt.figure(figsize=(10, 6))
plt.plot(df["Fecha"],df["Banca comercial"],label="Banca comercial",color="red")
plt.plot(df["Fecha"],df["Banca de desarrollo"] ,label="Banca de desarrollo",color="black")
plt.plot(df1["Fecha"],df1["Vivienda"],label="Vivienda",color="blue")
plt.plot(df1["Fecha"],df1["Consumo"] ,label="Consumo",color="green")
plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Credito vigente a empresas.png', dpi=300)
plt.show()




