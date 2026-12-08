# -*- coding: utf-8 -*-
"""
Created on Sun Feb 11 19:00:07 2024

@author: hecto
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Reading the CSV file
df = pd.read_csv("Indice de estres.csv", encoding='ISO-8859-1')

# Converting dates
df["Fechas"] = pd.to_datetime(df['Fechas'], format='%d/%m/%Y')

# Filtering to keep only data from 2021 onwards
df_2021_onwards = df[df["Fechas"] >= pd.to_datetime("2021-01-01")]

# Creating the stack plot with filtered data
plt.figure(figsize=(10, 6))
plt.stackplot(df_2021_onwards["Fechas"], df_2021_onwards['Deuda'], df_2021_onwards['Accionario'], df_2021_onwards['Cambiario'], df_2021_onwards['Derivados'], df_2021_onwards['Instituciones de Crédito'], df_2021_onwards['Riesgo País'],
              labels=['Deuda', 'Accionario', 'Cambiario', 'Derivados', 'Instituciones de Crédito', 'Riesgo País'])
start_date = pd.to_datetime("2021-01-01")
end_date = pd.to_datetime("2023-11-01")
plt.gca().set_xlim([start_date, end_date])
plt.legend(frameon=False, fontsize="small")

# Setting the x-axis labels
plt.gca().xaxis.set_major_locator(mdates.YearLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))

plt.gcf().autofmt_xdate()  # Auto format for x-axis dates

# Rotating the x-axis labels
plt.xticks(rotation=45)
plt.ylim(ymin=0,ymax=1.25)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Indice de estres.png', dpi=600)
plt.show()

