# -*- coding: utf-8 -*-
"""
Created on Tue Feb 20 13:49:15 2024

@author: hecto
"""


import statsmodels.api as sm
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.dates as mdates
# Suponiendo que df es tu DataFrame y contiene una columna 'inflacion'

# Crear una versión retrasada de la inflación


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
Y=SUB.join(FIXM, how='inner')
Y=Y.join(ESUB, how='inner')
Y=Y.join(INF, how='inner')




Y['SubLag'] = Y['Sub'].shift(1)
Y['FIXLag'] = Y['FIX'].shift(1)
Y['EUALag'] = Y['EUA'].shift(1)
Y["Suma"]=Y['FIXLag']+Y['EUALag'] 
# Eliminar las filas con valores NaN resultantes del lagging
df = Y.dropna()

# Definir la variable dependiente y las independientes
y = df['Sub']
X = df[['SubLag',"Exp","Suma"]]  # Reemplaza 'otras_variables' con las columnas reales # Añadir una constante al modelo

# Ajustar el modelo
model = sm.OLS(y, X).fit()

# Ver el resumen del modelo
print(model.summary())

Y=Y.reset_index()
Y["Fecha"] = pd.to_datetime(Y['Fecha'], format='%Y-%m')
plt.plot(Y["Sub"],label="Observación",color="black")
plt.plot(model.predict(),label="Predicción",color="red")
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.legend(frameon=False)

P=model.get_prediction(df[['SubLag', 'Exp', 'Suma']])
pred_summary_frame=P.summary_frame()
intervalo_inferior = pred_summary_frame['mean_ci_lower']
intervalo_superior = pred_summary_frame['mean_ci_upper']
predicciones_medias=pred_summary_frame['mean']
plt.figure(figsize=(10, 6))


df=df.reset_index()
plt.plot(df['Fecha'], df['Sub'], label="Observaciones",color="black")
plt.plot(df['Fecha'], model.predict(), '-', label="Predicciones",color="red")
plt.fill_between(df['Fecha'], intervalo_inferior, intervalo_superior, color='gray', alpha=0.2, label="Intervalo de confianza al 95%")






'''
from statsmodels.sandbox.regression.gmm import GMM
import numpy as np

# Asegurarse de que df es tu DataFrame y contiene las columnas 'Inflacion I' y 'Tasa'

# Crear una versión retrasada de la inflación
Ym['inflacion_lag'] = Ym['Inflacion I'].shift(1)

# Definir la variable endógena y las exógenas
y = Ym['Inflacion I'][1:]  # La inflación es la variable principal
X = Ym[['inflacion_lag', 'Tasa']][1:]  # Usar inflación retrasada y tasa como variables exógenas

# Agregar una constante a las variables exógenas
X = sm.add_constant(X)

# Definir las variables instrumentales. En este caso, vamos a usar las mismas variables exógenas como instrumentos
instruments = X.copy()

# Ajustar el modelo GMM
model = GMM(endog=y, exog=X, instrument=instruments, missing='drop')
results = model.fit()

# Ver el resumen del modelo
print(results.summary())

# Graficar los datos originales y los ajustes del modelo
plt.figure(figsize=(10, 6))
plt.plot(Ym['Inflacion I'].index, Ym['Inflacion I'], label='Inflación Observada')
plt.plot(Ym['Inflacion I'].index[1:], results.fittedvalues, label='Inflación Ajustada por GMM', linestyle='--')
plt.legend()
plt.show()
'''





