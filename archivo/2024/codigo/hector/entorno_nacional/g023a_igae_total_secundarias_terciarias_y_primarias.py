# -*- coding: utf-8 -*-
"""
Created on Sat Dec 23 11:20:31 2023

@author: hecto
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

IGAE=pd.read_csv("IGAE separado.csv")

x=IGAE["ANO"]
TD=IGAE["TD"]
APD=IGAE["APD"]
ASD=IGAE["ASD"]
ATD=IGAE["ATD"]
TT=IGAE["TT"]
APT=IGAE["APT"]
AST=IGAE["AST"]
ATT=IGAE["ATT"]


IGAE['ANO'] = pd.to_datetime(IGAE['ANO'], format='%d/%m/%Y')
IGAE.set_index('ANO', inplace=True)

plt.figure(figsize=(10, 6))
plt.plot(IGAE["TD"],label="Total",color="black")
plt.plot(IGAE["ASD"],label="Actividades secundarias",color="red")
plt.plot(IGAE["ATD"],label="Actividades terciarias",color="blue")
plt.plot(IGAE["TT"],color="black",linestyle="--")
plt.plot(IGAE["AST"],linestyle="--",color="red")
plt.plot(IGAE["ATT"],linestyle="--",color="blue")

plt.legend(frameon=False, loc='lower left')
plt.text(IGAE.index[-5],69 + 0.5,'Diciembre',ha='center', va='bottom')

start_date = pd.to_datetime("2017-01-01")
end_date = pd.to_datetime("2023-12-01")
plt.gca().set_xlim([start_date, end_date])
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Actividades s y t.png', dpi=300)
plt.show()

plt.figure(figsize=(10, 6))
plt.plot(IGAE["APD"],label="Actividades primarias",color="orange")

plt.plot(IGAE["APT"],linestyle="--",color="orange")
plt.legend(frameon=False)


plt.text(IGAE.index[-5],90+0.5,'Diciembre',ha='center', va='bottom')
start_date = pd.to_datetime("2017-01-01")
end_date = pd.to_datetime("2023-12-01")
plt.gca().set_xlim([start_date, end_date])
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Actividades p.png', dpi=300)
plt.show()
