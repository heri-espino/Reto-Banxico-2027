# -*- coding: utf-8 -*-
"""
Created on Sun Feb 25 20:39:19 2024

@author: hecto
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates



T1 = pd.read_csv("Curva de rendimientos.csv", encoding='ISO-8859-1')

T1['Rendimiento'] = T1['Rendimiento'].interpolate(method='linear')
T1=T1.dropna()
plt.plot(T1["Periodo"], T1["Rendimiento"])
plt.ylim(ymin=9)