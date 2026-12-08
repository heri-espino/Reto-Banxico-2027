# -*- coding: utf-8 -*-
"""
Created on Sat Feb  3 22:39:36 2024

@author: hecto
"""

import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.api import VAR
from scipy.stats import pearsonr
import pandas as pd
from statsmodels.tsa.stattools import adfuller
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan, acorr_ljungbox
from scipy import stats
import matplotlib.dates as mdates

###### Leer bases de datos 
TIIE=pd.read_csv("TIIE.csv")

TIIE['Fecha'] = pd.to_datetime(TIIE['Fecha'],format="mixed")
TIIE.set_index('Fecha', inplace=True)

TIIEM = TIIE.resample('M').mean()
TIIEM.index = TIIEM.index.strftime('%Y-%m')



plt.plot(TIIEM["Tasa"])

INT=pd.read_csv("Inflacion mensual interanual.csv")
INT['Fecha'] = pd.to_datetime(INT['Fecha'],format="mixed")
INT.set_index('Fecha', inplace=True)
INT.index = INT.index.strftime('%Y-%m')
plt.plot(INT["Inflacion I"])


Y = TIIEM.join(INT, how='inner')


plt.plot(Y["Tasa"])
plt.plot(Y["Inflacion I"])


Ym=Y.iloc[len(Y)-6*12:len(Y)]
plt.plot(Ym["Tasa"])
plt.plot(Ym["Inflacion I"])



##### Encontrar un modelo
Ym=Ym.dropna()
model = VAR(Ym)
model_fitted = model.fit()
model_fitted.summary()

results = model.fit(2)
results.summary()
print(results)

results.plot()
results.plot_acorr()
model.select_order(15)
results = model.fit(maxlags=15, ic='aic')

lag_order = results.k_ar



# Aplicar transformaciones y diferencias 
Ym=Ym.dropna()
data = np.log(Ym)
last_value1 = data.iloc[-1][1]
data=data.diff().dropna()
last_value2 = data.iloc[-1][1]
data=data.diff().dropna()
last_value3= data.iloc[-1][1]
data=data.diff().dropna()
plt.plot(data["Tasa"])
plt.plot(data["Inflacion I"])

# Verificar estacionariedad 
resultado_adf = adfuller(data["Inflacion I"])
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

#### Pronosticar 
results.forecast(data.values[-lag_order:], 10)
results.plot_forecast(11)
results.summary()

### Sarima
mod = sm.tsa.statespace.SARIMAX(data["Inflacion I"],data["Tasa"], trend='c', order=(2,1,0))
res = mod.fit(disp=False)
print(res.summary())


### Imprimir gráficas 
def forecast_with_multiple_confidence_intervals(results, steps, alphas):
    """
    Convert VAR model forecast to a DataFrame including multiple confidence intervals.

    Parameters:
    - results: The fitted VAR model results from statsmodels.
    - steps: Number of steps to forecast.
    - alphas: List of significance levels for the confidence intervals.

    Returns:
    - DataFrame with forecast and multiple confidence intervals.
    """
    # Obtener la última observación
    last_obs = results.endog[-15:]

    # Realizar pronóstico
    forecast = results.forecast(last_obs, steps=steps)
    forecast_df = pd.DataFrame(forecast, columns=[f'Forecast_{var}' for var in results.names])

    for alpha in alphas:
        # Calcular intervalos de confianza para cada nivel de significancia en alphas
        _, lower, upper = results.forecast_interval(last_obs, steps=steps, alpha=alpha)

        # Agregar los intervalos de confianza al DataFrame
        lower_df = pd.DataFrame(lower, columns=[f'Lower_CI_{alpha}_{var}' for var in results.names])
        upper_df = pd.DataFrame(upper, columns=[f'Upper_CI_{alpha}_{var}' for var in results.names])
        forecast_df = pd.concat([forecast_df, lower_df, upper_df], axis=1)

    return forecast_df

predicciones=forecast_with_multiple_confidence_intervals(results,12,[0.1,0.05,0.025,0.01])
predicciones.to_csv('Predicciones VAR.csv', index=False)

ultima_fecha_Ym = pd.to_datetime(Ym.index[-1])
ultimos_valores_Ym = Ym.iloc[-1][['Inflacion I', 'Tasa']]  # Asumiendo que estas son las columnas de interés en Ym

# Crea un DataFrame para la última observación con nombres de columnas como en 'predicciones'
ultima_observacion = pd.DataFrame([ultimos_valores_Ym.values], columns=['Forecast_Inflacion I', 'Forecast_Tasa'])

# Añade NaN para las otras columnas en 'predicciones' para que coincidan las dimensiones
for col in predicciones.columns:
    if col not in ultima_observacion.columns:
        ultima_observacion[col] = pd.NA

# Reordena las columnas de ultima_observacion para que coincidan con 'predicciones'
ultima_observacion = ultima_observacion.reindex(predicciones.columns, axis=1)

# Concatena la última observación con 'predicciones'
predicciones_actualizadas = pd.concat([ultima_observacion, predicciones]).reset_index(drop=True)

# Genera el nuevo índice de fechas comenzando desde la última fecha de Ym
nuevas_fechas = pd.date_range(start=ultima_fecha_Ym, periods=len(predicciones_actualizadas), freq='MS')

# Asigna el nuevo índice de fechas al DataFrame 'predicciones_actualizadas'
predicciones_actualizadas.index = nuevas_fechas

# Si necesitas que el índice tenga el formato de 'Año-Mes'
predicciones_actualizadas.index = predicciones_actualizadas.index.strftime('%Y-%m')



plt.figure(figsize=(10, 6))
plt.axhline(y=3,color="midnightblue",linewidth=1,linestyle="--",label="Objetivo")
predicciones_actualizadas['Lower_CI_0.01_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
predicciones_actualizadas['Upper_CI_0.01_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
predicciones_actualizadas['Lower_CI_0.025_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
predicciones_actualizadas['Upper_CI_0.025_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
predicciones_actualizadas['Lower_CI_0.05_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
predicciones_actualizadas['Upper_CI_0.05_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
predicciones_actualizadas['Lower_CI_0.1_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
predicciones_actualizadas['Upper_CI_0.1_Inflacion I'][0]=predicciones_actualizadas['Forecast_Inflacion I'][0]
plt.plot(Ym["Inflacion I"],color="black")
plt.plot(predicciones_actualizadas["Forecast_Inflacion I"],linestyle="--",color="red",label="Pronóstico")
plt.fill_between(predicciones_actualizadas.index,predicciones_actualizadas['Lower_CI_0.01_Inflacion I'],predicciones_actualizadas['Upper_CI_0.01_Inflacion I'], color='lightsteelblue', alpha=0.5,edgecolor=None,label="99%")
plt.fill_between(predicciones_actualizadas.index,predicciones_actualizadas['Lower_CI_0.025_Inflacion I'],predicciones_actualizadas['Upper_CI_0.025_Inflacion I'], color='royalblue', alpha=0.2,edgecolor=None,label="97.5%")
plt.fill_between(predicciones_actualizadas.index,predicciones_actualizadas['Lower_CI_0.05_Inflacion I'],predicciones_actualizadas['Upper_CI_0.05_Inflacion I'], color='blue', alpha=0.2,edgecolor=None,label="95%")
plt.fill_between(predicciones_actualizadas.index,predicciones_actualizadas['Lower_CI_0.1_Inflacion I'],predicciones_actualizadas['Upper_CI_0.1_Inflacion I'], color='darkblue', alpha=0.2,edgecolor=None,label="90%")
ax = plt.gca()  # Obtiene el objeto Axes actual

# Genera las nuevas etiquetas de fecha

nuevas_etiquetas =['E\n2018', '', '', 'A', '', '', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2019', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2020', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2021', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2022', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2023', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ',
 'E\n2024', ' ', ' ', 'A', ' ', ' ', 'J', ' ', ' ', 'O', ' ', ' ']




# Establece las nuevas etiquetas en el eje X
# Asegúrate de que el número de etiquetas coincida con el número de ticks en el eje X
ax.set_xticklabels(nuevas_etiquetas, ha='right')  # Ajusta la rotación y la alineación según sea necesario
plt.axhline(y=0,color="black",linewidth=0.5)
plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

### Cambiar límite en un futuro
plt.xlim(xmin=0.5,xmax=85)
plt.savefig('VAR.png',dpi=600)
plt.show()





##### Prueba de causalidad
causality_results=results.test_causality('Inflacion I', ['Tasa'], kind='f')
print("Causality Test Results:")
print("-----------------------")
print("Test statistic:", causality_results.test_statistic)
print("P-value:", causality_results.pvalue)
print("Degrees of freedom:", causality_results.df)
print("Conclusion:", "No se puede rechazar la hipótesis nula de no causalidad" if causality_results.pvalue < 0.05 else "Fail to reject the null hypothesis of no causality")


####### Residuos 
residuos = results.resid

###### Varianza constante
plt.plot(residuos["Inflacion I"])
plt.show()
I = model_fitted.endog_lagged[:, -1]
I = I[-57:]
for column in residuos.columns:
    # Los residuos de la variable actual
    resid = residuos[column]

    # Necesitas especificar las variables independientes para la prueba. 
    # Aquí, usamos las variables endógenas retrasadas como regresores. Puedes obtenerlas de 'model_fitted.endog_lagged'
    # Asegúrate de incluir una constante.
    X = np.column_stack([np.ones(len(resid)), I])
    # Realiza la prueba de Breusch-Pagan
    bp_test = het_breuschpagan(resid, X)
    
    # Desempaqueta los resultados
    bp_statistic, bp_pvalue = bp_test[:2]
    
    # Imprime los resultados para la variable actual
    print(f'Variable: {column}')
    print(f'Estadística de la prueba de Breusch-Pagan: {bp_statistic}')
    print(f'P-valor de la prueba de Breusch-Pagan: {bp_pvalue}\n')
    
    # Interpreta los resultados
    if bp_pvalue < 0.05:
        print(f"Para la variable {column}, rechazamos la hipótesis nula de homoscedasticidad, lo que sugiere la presencia de heteroscedasticidad en los residuos.\n")
    else:
        print(f"Para la variable {column}, no podemos rechazar la hipótesis nula, lo que sugiere que los residuos son homoscedásticos.\n")


###### Autocorrelacion en los residuos 
ljung_box_result = acorr_ljungbox(residuos["Inflacion I"], lags=[15], return_df=True)

lj=ljung_box_result.values[0][1]

if lj < 0.05:
    print(f"Para la variable {column}, rechazamos la hipótesis nula de no autocorrelación en los residuos.\n")
else:
    print(f"Para la variable {column}, no podemos rechazar la hipótesis nula de no autocorrelación en los residuos.\n")

#### Normalidad 
jb_statistic, jb_pvalue, _, _ = jarque_bera(residuos["Inflacion I"])

# Muestra los resultados
print(f"Estadística de Jarque-Bera: {jb_statistic}, p-valor: {jb_pvalue}")

# Interpreta los resultados
if jb_pvalue < 0.05:
    print("Rechazamos la hipótesis nula de normalidad.")
else:
    print("No podemos rechazar la hipótesis nula de normalidad.")

###### Media cero
t_statistic, p_value = stats.ttest_1samp(residuos["Inflacion I"], 0)

print(f"Estadística t: {t_statistic}, p-valor: {p_value}")

if p_value < 0.05:
    print("Rechazamos la hipótesis nula, lo que sugiere que la media de los residuos no es cero.")
else:
    print("No podemos rechazar la hipótesis nula, lo que sugiere que la media de los residuos es cero.")




'''
fig = results.plot_forecast(steps=9)

# Obtener los ejes actuales y realizar ajustes
ax = fig.get_axes()[1]  # Asume que el pronóstico está en el primer eje

# Personalizar el gráfico
ax.set_title("") 
ax.get_lines()[1].set_color('red') # Establecer un título personalizado
ax.legend([' Observación ','Pronóstico', 'Intervalo de confianza 95%'],frameon=False) 

for collection in ax.collections:
    if collection.get_label() == 'confidence interval':
        collection.set_edgecolor('gray')
        collection.set_facecolor('lightgray')
        collection.set_linestyles('--')


# Mostrar el gráfico
plt.show()
'''





'''
ultimo_mes = pd.to_datetime(TIIEM.index[-1])

# Sumamos un mes al último índice
siguiente_mes = (ultimo_mes + pd.DateOffset(months=1)).strftime('%Y-%m')

# Creamos el nuevo dato como un DataFrame o Serie
# Aquí se crea como un DataFrame
nuevo_dato = pd.DataFrame({'Tasa': [11.25]}, index=[siguiente_mes])


TIIEM=pd.concat([TIIEM, nuevo_dato])


ultimo_mes = pd.to_datetime(TIIEM.index[-1])

# Sumamos un mes al último índice
siguiente_mes = (ultimo_mes + pd.DateOffset(months=1)).strftime('%Y-%m')

# Creamos el nuevo dato como un DataFrame o Serie
# Aquí se crea como un DataFrame
nuevo_dato = pd.DataFrame({'Tasa': [10]}, index=[siguiente_mes])


TIIEM=pd.concat([TIIEM, nuevo_dato])
'''






