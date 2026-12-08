# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 21:00:01 2024

@author: hecto
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

df = pd.read_csv("Exportaciones manufactureras.csv")
df['Fecha'] = pd.to_datetime(df['Fecha'], format='%d/%m/%Y')
df.set_index('Fecha', inplace=True)

total = df["Total"]
auto =df["Automotriz"]
no_auto =df["No automotriz"]
x = [
    "01/2017", "04/2017", "07/2017", "10/2017"
    "01/2018", "04/2018", "07/2018", "10/2018",
    "01/2019", "04/2019", "07/2019", "10/2019",
    "01/2020", "04/2020", "07/2020", "10/2020",
    "01/2021", "04/2021", "07/2021", "10/2021",
    "01/2022", "04/2022", "07/2022", "10/2022",
    "01/2023", "04/2023", "07/2023", "10/2023"
]
ejex=[i for i in range(len(total))]

plt.figure(figsize=(10, 6))
plt.plot(total,label="Total",linewidth=3,color="black")
plt.plot(auto,label="Automotriz",color="green",linestyle="--")
plt.plot(no_auto,label="No Automotriz",color="red",marker=".")
start_date = pd.to_datetime("2017-01-01")
end_date = pd.to_datetime("2024-01-01")
plt.gca().set_xlim([start_date, end_date])

plt.text(end_date,29, 'Enero', horizontalalignment='right', verticalalignment='bottom')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.legend(frameon=False,fontsize=9)
plt.savefig('Manufactureras.png', dpi=300)
plt.show()

(total[-1]-total[-4])/total[-4]

(auto[-1]-auto[-4])/auto[-4]
(no_auto[-1]-no_auto[-4])/no_auto[-4]


