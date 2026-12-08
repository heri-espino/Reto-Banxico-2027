# -*- coding: utf-8 -*-
"""
Created on Fri Feb 23 01:13:36 2024

@author: hecto
"""



import statsmodels.api as sm
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.dates as mdates
INFA = pd.read_csv('INFLACIONANUAL.csv')

INFA = pd.DataFrame(INFA)

INPC=INFA["INPC"]
SUB=INFA["Subyacente"]
NOSUB=INFA["NoSubyacente"]
X = INFA[['Subyacente',"NoSubyacente"]]  

model = sm.OLS(INPC, X).fit()
print(model.summary())
plt.plot(INPC,label="Observación",color="black")
plt.plot(model.predict(),label="Predicción",color="red")

#### Ejemplo diciembre 
0.7512*5.09+0.2465*3.39