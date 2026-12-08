# -*- coding: utf-8 -*-
"""
Created on Sat Dec 23 11:20:31 2023

@author: hecto
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

IGAE=pd.read_csv("IGAE.csv")

x=IGAE["ANO"]
TD=IGAE["TD"]
APD=IGAE["APD"]
ASD=IGAE["ASD"]
ATD=IGAE["ATD"]
TT=IGAE["TT"]
APT=IGAE["APT"]
AST=IGAE["AST"]
ATT=IGAE["ATT"]


plt.figure(figsize=(10, 6))
plt.plot(TD,label="Total",color="black")
plt.plot(ASD,label="Actividades secundarias",color="red")
plt.plot(ATD,label="Actividades terciarias",color="blue")
plt.plot(TT,color="black",linestyle="--")
plt.plot(AST,linestyle="--",color="red")
plt.plot(ATT,linestyle="--",color="blue")


x_ticks=IGAE.index[::12] 
x

plt.legend(frameon=False,bbox_to_anchor=(0.5, 1.15), loc='upper center')
plt.text(75,69,'Septiembre',ha='center', va='bottom')
plt.xticks(x_ticks, x[::12])


plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Actividades s y t.png', dpi=300)
plt.show()

plt.figure(figsize=(10, 6))
plt.plot(APD,label="Actividades primarias",color="orange")

plt.plot(APT,linestyle="--",color="orange")
plt.legend(frameon=False)
plt.xticks(x_ticks, x[::12])

plt.text(75,90+0.5,'Septiembre',ha='center', va='bottom')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Actividades p.png', dpi=300)
plt.show()
