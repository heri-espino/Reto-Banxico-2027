# -*- coding: utf-8 -*-
"""
Created on Sat Feb  3 22:39:36 2024

@author: hecto
"""

import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.api import VAR
from scipy.stats import pearsonr
import pandas as pd
from statsmodels.tsa.stattools import adfuller
import numpy as np

TIIE=pd.read_csv("TIIE.csv")

TIIE['Fecha'] = pd.to_datetime(TIIE['Fecha'],format="mixed")
TIIE.set_index('Fecha', inplace=True)

TIIEM = TIIE.resample('M').mean()
TIIEM.index = TIIEM.index.strftime('%Y-%m')
plt.plot(TIIEM["Tasa"])

INF=pd.read_csv("Inflacion mensual.csv")
INF['Fecha'] = pd.to_datetime(INF['Fecha'],format="mixed")
INF.set_index('Fecha', inplace=True)
INF.index = INF.index.strftime('%Y-%m')


IGAE=pd.read_csv("IGAE.csv")
IGAE['Fecha'] = pd.to_datetime(IGAE['Fecha'],format="mixed")
IGAE.set_index('Fecha', inplace=True)
IGAE.index = IGAE.index.strftime('%Y-%m')

Y = TIIEM.join(INF, how='inner')
Y=Y.join(IGAE, how='inner')

Y.reset_index()

plt.plot(Y["Tasa"])
plt.plot(Y["Inflacion"])
plt.plot(Y["IGAE"])

Ym=Y.iloc[len(Y)-6*12:len(Y)]
plt.plot(Ym["Tasa"])
plt.plot(Ym["Inflacion"])
plt.plot(Ym["IGAE"])




avg, dev = Ym["Tasa"].mean(), Ym["Tasa"].std()
A = (Ym["Tasa"] - avg) / dev
plt.plot(A)
plt.axhline(0, linestyle='--', color='k', alpha=0.3)


D = A.diff().dropna()
DD=D.diff().dropna()
plt.plot(DD)
plt.axhline(0, linestyle='--', color='k', alpha=0.3)



resultado_adf = adfuller(DD)

print('Estadístico ADF:', resultado_adf[0])
print('p-valor:', resultado_adf[1])
print('Valores Críticos:')
for key, value in resultado_adf[4].items():
    print(f'   {key}: {value}')

# Interpretación del resultado
if resultado_adf[1] > 0.05:
    print("La serie no es estacionaria")
else:
    print("La serie es estacionaria")


















model = VAR(Y)
model_fitted = model.fit()
model_fitted.summary()

results = model.fit(2)

results.summary()
print(results)

results.plot()
results.plot_acorr()

model.select_order(15)

results = model.fit(maxlags=15, ic='aic')

lag_order = results.k_ar

data = np.log(Ym).diff().dropna()
results.forecast(data.values[-lag_order:], 5)
results.plot_forecast(20)

results.summary()






