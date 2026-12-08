# -*- coding: utf-8 -*-
"""
Created on Sun Feb 25 21:40:48 2024

@author: hecto
"""

# Load the statsmodels api
import statsmodels.api as sm
import pandas as pd
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np



# Load your dataset
endog = pd.read_csv('brechap.csv')
IGAE=endog["IGAE"]
FECHA=endog["Fecha"]

endog['PIB'] = endog['PIB'].interpolate(method='linear')
endog=endog.dropna()
# Fit a local level model
mod_ll = sm.tsa.UnobservedComponents(endog["PIB"], 'local level')
# Note that mod_ll is an instance of the UnobservedComponents class

# Fit the model via maximum likelihood
res_ll = mod_ll.fit()
# Note that res_ll is an instance of the UnobservedComponentsResults class

# Show the summary of results
print(res_ll.summary())

pred = res_ll.get_prediction(start=0, end=len(endog)-1) 
pred_conf = pred.conf_int()
pred_conf=pred_conf.iloc[1:]
PIB=endog.iloc[1:]
PIB=PIB.reset_index()["PIB"]
IGAEM=IGAE.iloc[1:]
IGAEM=IGAEM.dropna()
IGAEM=IGAEM.reset_index()["IGAE"]
x=[i for i in range(len(PIB))]
plt.figure(figsize=(10, 6))
plt.plot(PIB,label="PIB",color="red")
plt.plot(IGAEM,label="IGAE",color="black")
plt.fill_between(PIB.index,pred_conf['lower PIB'],pred_conf['upper PIB'], color='blue', alpha=0.2,edgecolor=None,label="Intervalo al 95% de confianza")
plt.axhline(y=0,color="black",linewidth=0.5)
plt.legend(frameon=False,loc="lower left")
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.xlim(xmin=0,xmax=80)
plt.ylim(ymax=6)
plt.savefig('Brecha del producto.png', dpi=300)
plt.show()
media_por_fila = pred_conf.mean(axis=1)

# Si quieres añadir esta media como una nueva columna en tu DataFrame
pred_conf['Media'] = media_por_fila

# Mostrando el DataFrame con la nueva columna 'Media'
print(pred_conf)







'''
# Show a plot of the estimated level and trend component series
fig_ll = res_ll.plot_components()



fig = res_ll.plot_components()
for ax in fig.axes:
    if ax.get_legend() is not None:
        ax.get_legend().remove()



# We could further add a damped stochastic cycle as follows
mod_cycle = sm.tsa.UnobservedComponents(endog, 'local level', cycle=True,
                                        damped_cycle=True,
                                        stochastic_cycle=True)
res_cycle = mod_cycle.fit()


fig = res_cycle.plot_components()
for ax in fig.axes:
    if ax.get_legend() is not None:
        ax.get_legend().remove()


# Show the summary of results
print(res_cycle.summary())
'''
