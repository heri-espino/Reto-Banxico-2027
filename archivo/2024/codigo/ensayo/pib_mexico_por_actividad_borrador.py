# -*- coding: utf-8 -*-
"""
Created on Wed Feb 14 09:17:12 2024

@author: pablo
"""

import roman
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

def mas_menos(vec):
    cp=[]
    cn=[]
    for i in vec:
        if i>0:
            cp.append(i)
            cn.append(0)
        else:
            cp.append(0)
            cn.append(i)
    return cp,cn
'''
PIB (datos del reporte de estabilidad)
'''


pib = [1.4, -0.4, 0.5, -0.2, 0.1, -0.1, -0.2, -0.8, -1.2, -15.0, 15.4, 4.3, 0.5, 0.7, -0.4, 1.1, 1.6, 1.0, 1.2, 0.7, 0.6, 0.9, 1.1]
primarias = [0.2, 0.5, -2.5, 3.0, 0.8, -1.6, -0.4, -0.5, 1.6, 0, 0, -4.3, 1.7, 2.3, -1.4, 0.5, 0.0, 0.3, -0.2, 4.5, -3.9, 2.2, 2.6]
secundarias = [0.6, -0.5, 0.2, -0.8, -0.2, 0.4, -1.1, -2.2, -0.8, 0, 0, 4.6, -0.8, 0.2, 0.6, 1.5, 2.6, 0.5, 0.9, 0.9, 0.6, 1.5, 1.3]
terciarias = [1.5, -0.1, 0.7, 0.0, 0.1, -0.1, 0.2, -0.1, -1.3, 0, 0, 4.6, 0.9, 0.8, -1.2, 0.7, 1.2, 1.2, 1.4, 0.4, 0.7, 0.6, 0.9]
positivo=[]
negativo=[]
for i in range(len(pib)):
    if i ==10:
        positivo.append(16)
    else: 
        positivo.append(0)
for i in range(len(pib)):
    if i ==9:
        negativo.append(-16)
    else: 
        negativo.append(0)
x1=[i for i in range(len(pib))]
plt.figure(figsize=(10, 6))
plt.plot(x1,pib,color="black",marker="o",markersize=3)
plt.bar(x1,positivo,color="grey",width=0.4)
plt.bar(x1,negativo,color="grey",width=0.4)
pp,pn=mas_menos(primarias)
sp,sn=mas_menos(secundarias)
tp,tn=mas_menos(terciarias)
plt.bar(x1,pp,color="orange",label="Actividades primarias",width=0.4)
plt.bar(x1,sp,bottom=pp,color="red",label="Actividades secundarias",width=0.4)
plt.bar(x1,tp,bottom=np.array(sp) + np.array(pp),label="Actividades terciarias",color="blue",width=0.4)
plt.bar(x1,pn,color="orange",width=0.4)
plt.bar(x1,sn,bottom=pn,color="red",width=0.4)
plt.bar(x1,tn,bottom=np.array(sn) + np.array(pn),width=0.4,color="blue")
x=[roman.toRoman(1)+"\n2018",roman.toRoman(2),roman.toRoman(3),roman.toRoman(4),roman.toRoman(1)+"\n2019",roman.toRoman(2),roman.toRoman(3),roman.toRoman(4),roman.toRoman(1)+"\n2020",roman.toRoman(2),roman.toRoman(3),roman.toRoman(4),roman.toRoman(1)+"\n 2021",roman.toRoman(2),roman.toRoman(3),roman.toRoman(4),roman.toRoman(1)+"\n 2022",roman.toRoman(2),roman.toRoman(3),roman.toRoman(4),roman.toRoman(1)+"\n2023",roman.toRoman(2),roman.toRoman(3)]
plt.xticks(np.arange(len(x)),x)
plt.axhline(y=0, color='black', linestyle='-',linewidth=1)
plt.legend(frameon=False)
#plt.ylim(-19, 16)  # Ajusta los límites según tus necesidades
plt.savefig('PIB por componentes.png', dpi=300)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.show()
