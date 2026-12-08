# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 13:18:01 2024

@author: hecto
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

T1 = pd.read_csv("Tasa objetivo.csv", encoding='ISO-8859-1')
T1["Fechas"] = pd.to_datetime(T1['Fechas'], format='%d/%m/%Y')
T1.set_index('Fechas', inplace=True)
T2 = pd.read_csv("Target rate.csv", encoding='ISO-8859-1')
T2["Fechas"] = pd.to_datetime(T2['Fechas'], format='%d/%m/%Y')
T2.set_index('Fechas', inplace=True)

T = T1.join(T2, how='inner')
plt.figure(figsize=(10, 6))
plt.plot( T["Tasa"],label="México",color="green",linewidth=3)
plt.plot( T["Target"],label="EE.UU.",color="#000080")
plt.fill_between(T.index, T['Tasa'], T['Target'], color='gray', alpha=0.1)
start_date = pd.to_datetime("2016-01-01")
end_date = pd.to_datetime("2024-03-22")
plt.gca().set_xlim([start_date, end_date])
plt.text(end_date,-0.28, 'Marzo', horizontalalignment='right', verticalalignment='bottom')


plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

# Saving the figure
plt.savefig('Tasas objetivos.png', dpi=600)

# Showing the plot
plt.show()


D=T["Tasa"]-T["Target"]
plt.figure(figsize=(10, 6))
plt.plot(D,color="#008000")
start_date = pd.to_datetime("2016-01-01")
end_date = pd.to_datetime("2024-03-22")
plt.gca().set_xlim([start_date, end_date])
plt.text(end_date,2.6, 'Marzo', horizontalalignment='right', verticalalignment='bottom')

plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

# Saving the figure
plt.savefig('Diferencial tasas objetivos.png', dpi=600)