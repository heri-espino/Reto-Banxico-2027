# -*- coding: utf-8 -*-
"""
Created on Fri Feb 23 20:10:23 2024

@author: hecto
"""

import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import norm
import statsmodels.api as sm
import matplotlib.pyplot as plt
from datetime import datetime
import requests
from io import BytesIO
SUB=pd.read_csv("Inflacion subyacente mexico.csv")

SUB['Fecha'] = pd.to_datetime(SUB['Fecha'],format="mixed")
SUB.set_index('Fecha', inplace=True)
SUB.index = SUB.index.strftime('%Y-%m')

FIX=pd.read_csv("FIX.csv")
FIX['Fecha'] = pd.to_datetime(FIX['Fecha'],format="mixed")
FIX.set_index('Fecha', inplace=True)

FIXM = FIX.resample('M').mean()
FIXM.index = FIXM.index.strftime('%Y-%m')


ESUB=pd.read_csv("Expectativas de inflacion subyacente.csv")

ESUB['Fecha'] = pd.to_datetime(ESUB['Fecha'],format="mixed")
ESUB.set_index('Fecha', inplace=True)
ESUB.index = ESUB.index.strftime('%Y-%m')

INF=pd.read_csv("IEUA.csv")

INF['Fecha'] = pd.to_datetime(INF['Fecha'],format="mixed")
INF.set_index('Fecha', inplace=True)
INF.index = INF.index.strftime('%Y-%m')
Y=SUB.join(INF, how='inner')

plt.plot(SUB)
from statsmodels.tsa.stattools import adfuller
data= SUB.diff().dropna()
resultado_adf = adfuller(data)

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





fig, axes = plt.subplots(1, 2, figsize=(15,4))

fig = sm.graphics.tsa.plot_acf(SUB.iloc[1:], lags=35, ax=axes[0])
fig = sm.graphics.tsa.plot_pacf(SUB.iloc[1:], lags=35, ax=axes[1])

mod = sm.tsa.statespace.SARIMAX(Y["Sub"],Y["EUA"], trend='c', order=(2,1,0))
res = mod.fit(disp=False)
print(res.summary())

predict = res.get_prediction()
predict_ci = predict.conf_int()

predict.summary()
