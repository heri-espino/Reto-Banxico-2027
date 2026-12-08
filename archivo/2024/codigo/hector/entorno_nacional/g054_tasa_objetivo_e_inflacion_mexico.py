# -*- coding: utf-8 -*-
"""
Created on Tue Feb 27 23:11:46 2024

@author: hecto
"""


import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

T1 = pd.read_csv("Tasa objetivo.csv", encoding='ISO-8859-1')

T1["Fechas"] = pd.to_datetime(T1['Fechas'], format='%d/%m/%Y')
T1.set_index('Fechas', inplace=True)
T1 = T1.resample('M').last()

T2 = pd.read_csv("Inflacion mensual interanual COMP.csv")
T2["Fecha"] = pd.to_datetime(T2['Fecha'], format='%d/%m/%Y')
T2['Fecha'] = T2['Fecha'] + pd.offsets.MonthEnd(0)
T2.set_index('Fecha', inplace=True)



fig, ax1 = plt.subplots(figsize=(14,7))  # Configura el tamaño del gráfico

T = T1.join(T2, how='inner')
plt.figure(figsize=(10, 6))
plt.plot( T["Tasa"],label="Tasa Objetivo 1/",color="darkblue",linestyle="--")
plt.plot( T["Inflacion I"],label="Inflación",color="red")
start_date = pd.to_datetime("2016-02-01")
end_date = pd.to_datetime("2024-03-30")
plt.text(T.index[-1],1.84, 'Febrero', horizontalalignment='right', verticalalignment='bottom')
plt.gca().set_xlim([start_date, end_date])
plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

# Saving the figure
plt.savefig('Comparación tasa objetivo e inflación.png', dpi=600)

# Showing the plot
plt.show()
