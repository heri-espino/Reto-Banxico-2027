# -*- coding: utf-8 -*-
"""
Created on Thu Dec 21 13:54:59 2023

@author: hecto
"""

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt


#### Inflación anual
INFA = pd.read_csv('INFLACIONANUAL.csv')

INFA = pd.DataFrame(INFA)

INPC=INFA["INPC"]
SUB=INFA["Subyacente"]
NOSUB=INFA["NoSubyacente"]
plt.figure(figsize=(10, 6))
plt.plot(INPC,label="INPC",marker="H",markersize=2,color="black")
plt.plot(SUB,label="Subyacente",color="red")
plt.plot(NOSUB,label="No subyacente",color="green")
plt.legend(frameon=False)

x_ticks=INFA.index[::12] 
x=INFA["ANO"]
plt.xticks(x_ticks, x[::12])
plt.text(len(INFA)-6,-2.3,'Septiembre',ha='center', va='bottom')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Inflacion.png', dpi=300)
plt.show()