# -*- coding: utf-8 -*-
"""
Created on Thu Dec 21 13:54:59 2023

@author: hecto
"""

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt


#### Inflación anual
INFA = pd.read_csv('INFLACIONANUAL.csv',encoding='ISO-8859-1')


fechas = pd.date_range(start='2018-01-01', end='2024-02-01', freq='MS')

INFA["Fecha"]=fechas
# Crear un DataFrame vacío con ese índice
INFA['Fecha'] = pd.to_datetime(INFA['Fecha'], format='%d/%m/%Y')
INFA.set_index('Fecha', inplace=True)

INPC=INFA["INPC"]
SUB=INFA["Subyacente"]
NOSUB=INFA["NoSubyacente"]
plt.figure(figsize=(10, 6))
plt.plot(INPC,label="INPC",markersize=3,color="black",linewidth=3)
plt.plot(SUB,label="Subyacente",marker=".",color="red")
plt.plot(NOSUB,label="No subyacente",linestyle="--",color="green",linewidth=2)
plt.legend(frameon=False)
plt.gca().set_xlim(INFA.index.min(), INFA.index.max())
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
start_date = pd.to_datetime("2020-01-01")
end_date = pd.to_datetime("2024-02-01")
plt.text(end_date,-2.5, 'Marzo', horizontalalignment='right', verticalalignment='bottom')
plt.savefig('Inflacion.png', dpi=300)
plt.show()


AGR=INFA["Agropecuarios"]
EN=INFA["Energéticos"]
plt.figure(figsize=(10, 6))
plt.plot(AGR,label="Agropecuarios",color="midnightblue",linestyle="--",linewidth=2)
plt.plot(EN,label="Energéticos y tarifas autorizadas por el gobierno",color="darkred",marker=".",linewidth=2)
plt.plot(NOSUB,label="No subyacente",color="green",linewidth=3)
start_date = pd.to_datetime("2020-01-01")
end_date = pd.to_datetime("2024-02-02")
plt.text(end_date,-10.45, 'Marzo', horizontalalignment='right', verticalalignment='bottom')
plt.legend(frameon=False,loc="upper left",fontsize=9.9)
plt.gca().set_xlim(INFA.index.min(), INFA.index.max())
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Inflacion no subyacente.png', dpi=300)
plt.show()

