# -*- coding: utf-8 -*-
"""
Created on Thu Feb 29 23:40:12 2024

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


IG=pd.read_csv("IGAE 2.csv")
IG['Fecha'] = pd.to_datetime(IG['Fecha'],format="mixed")
IG.set_index('Fecha', inplace=True)
IG.index = IG.index.strftime('%Y-%m')
plt.plot(IG["Total"])

BR=pd.read_csv("Brecha.csv")
BR['Fecha'] = pd.to_datetime(BR['Fecha'],format="mixed")
BR.set_index('Fecha', inplace=True)
BR.index = BR.index.strftime('%Y-%m')


plt.plot(TIIEM["Tasa"])

INT=pd.read_csv("Inflacion mensual interanual.csv")
INT['Fecha'] = pd.to_datetime(INT['Fecha'],format="mixed")
INT.set_index('Fecha', inplace=True)
INT.index = INT.index.strftime('%Y-%m')
plt.plot(INT["Inflacion I"])


EXP=pd.read_csv("Expectativas especialistas.csv")
EXP['Fecha'] = pd.to_datetime(EXP['Fecha'],format="mixed")
EXP.set_index('Fecha', inplace=True)
EXP.index = EXP.index.strftime('%Y-%m')
plt.plot(EXP["Valor"])


EXP=pd.read_csv("Expectativas especialistas.csv")
EXP['Fecha'] = pd.to_datetime(EXP['Fecha'],format="mixed")
EXP.set_index('Fecha', inplace=True)
EXP.index = EXP.index.strftime('%Y-%m')
plt.plot(EXP["Valor"])

EUA=pd.read_csv("Inflacion EUA.csv")
EUA['Fecha'] = pd.to_datetime(EUA['Fecha'],format="mixed")
EUA.set_index('Fecha', inplace=True)
EUA.index = EUA.index.strftime('%Y-%m')
plt.plot(EUA["EUA"])




Y = EXP.join(INT, how='inner')
Y = TIIEM.join(Y, how='inner')  # Asegúrate de que esto es lo que quieres, parece redundante unir EXP nuevamente
Y = IG.join(Y, how="inner")
Y = EUA.join(Y, how="inner")



Y = Y.rename(columns={
    'Total': 'IGAE',
    'Tasa': 'TIIE',
    'Valor': 'Expectativas',
    'Inflacion I': 'Inflación',
    'EUA': 'Inflación EE.UU.'
})




Ym=Y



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
model.select_order(2)
results = model.fit(maxlags=2, ic='aic')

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
plt.plot(data["TIIE"])
plt.plot(data["Inflación"])

# Verificar estacionariedad 
resultado_adf = adfuller(data["Inflación"])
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
results.summary()



plt.figure(figsize=(10, 10))
results.plot_forecast(10)

plt.tight_layout()

plt.subplots_adjust(hspace=0.5)
for ax in plt.gcf().axes:
    if ax.get_legend():
        ax.get_legend().remove()

plt.savefig('Pronosticos de las cuatro variables.png',dpi=300)
plt.show()


### Imprimir gráficas 
def forecast_with_multiple_confidence_intervals(results, steps, alphas):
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
ultimos_valores_Ym = Ym.iloc[-1][['Inflación', 'TIIE']]  # Asumiendo que estas son las columnas de interés en Ym

# Crea un DataFrame para la última observación con nombres de columnas como en 'predicciones'
ultima_observacion = pd.DataFrame([ultimos_valores_Ym.values], columns=['Forecast_Inflación', 'Forecast_TIIE'])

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
plt.axhline(y=3, color="midnightblue", linewidth=1, linestyle="--", label="Objetivo")

# Asegúrate de que 'predicciones_actualizadas' ya esté definido y contenga las columnas adecuadas antes de ejecutar este bloque de código
predicciones_actualizadas['Lower_CI_0.01_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
predicciones_actualizadas['Upper_CI_0.01_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
predicciones_actualizadas['Lower_CI_0.025_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
predicciones_actualizadas['Upper_CI_0.025_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
predicciones_actualizadas['Lower_CI_0.05_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
predicciones_actualizadas['Upper_CI_0.05_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
predicciones_actualizadas['Lower_CI_0.1_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
predicciones_actualizadas['Upper_CI_0.1_Inflación'][0] = predicciones_actualizadas['Forecast_Inflación'][0]
# base=2 para cada dos años

Ym=Ym.reset_index()
Ym["Fecha"]=pd.to_datetime(Ym['Fecha'])
Ym.set_index('Fecha', inplace=True)

predicciones_actualizadas=predicciones_actualizadas.reset_index()
predicciones_actualizadas["index"]=pd.to_datetime(predicciones_actualizadas['index'])
predicciones_actualizadas.set_index('index', inplace=True)


################ Inflación
plt.plot(Ym["Inflación"], color="black", linewidth=2)
plt.plot(predicciones_actualizadas["Forecast_Inflación"], linestyle="--", color="black", linewidth=3, label="Pronóstico")

plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.01_Inflación'], predicciones_actualizadas['Upper_CI_0.01_Inflación'], color='lightsteelblue', alpha=0.5, edgecolor=None, label="99%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.025_Inflación'], predicciones_actualizadas['Upper_CI_0.025_Inflación'], color='royalblue', alpha=0.2, edgecolor=None, label="97.5%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.05_Inflación'], predicciones_actualizadas['Upper_CI_0.05_Inflación'], color='blue', alpha=0.2, edgecolor=None, label="95%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.1_Inflación'], predicciones_actualizadas['Upper_CI_0.1_Inflación'], color='darkblue', alpha=0.2, edgecolor=None, label="90%")

ax = plt.gca()  

plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

### Cambiar límite en un futuro
plt.gca().set_xlim(Ym.index.min(), predicciones_actualizadas.index.max())
plt.savefig('VAR con expectativas e IGAE.png',dpi=600)
plt.show()





############################## TIIE
plt.figure(figsize=(10, 6))
predicciones_actualizadas['Lower_CI_0.01_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
predicciones_actualizadas['Upper_CI_0.01_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
predicciones_actualizadas['Lower_CI_0.025_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
predicciones_actualizadas['Upper_CI_0.025_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
predicciones_actualizadas['Lower_CI_0.05_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
predicciones_actualizadas['Upper_CI_0.05_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
predicciones_actualizadas['Lower_CI_0.1_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
predicciones_actualizadas['Upper_CI_0.1_TIIE'][0] = predicciones_actualizadas['Forecast_TIIE'][0]
plt.plot(Ym["TIIE"], color="black", linewidth=2)
plt.plot(predicciones_actualizadas["Forecast_TIIE"], linestyle="--", color="black", linewidth=3, label="Pronóstico")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.01_TIIE'], predicciones_actualizadas['Upper_CI_0.01_TIIE'], color='lightgreen', alpha=0.5, edgecolor=None, label="99%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.025_TIIE'], predicciones_actualizadas['Upper_CI_0.025_TIIE'], color='limegreen', alpha=0.2, edgecolor=None, label="97.5%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.05_TIIE'], predicciones_actualizadas['Upper_CI_0.05_TIIE'], color='green', alpha=0.2, edgecolor=None, label="95%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.1_TIIE'], predicciones_actualizadas['Upper_CI_0.1_TIIE'], color='darkgreen', alpha=0.2, edgecolor=None, label="90%")

plt.legend(frameon=False)
plt.gca().set_xlim(Ym.index.min(), predicciones_actualizadas.index.max())

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Pronóstico VAR TIIE.png',dpi=600)
plt.show()
##############################IGAE

predicciones_actualizadas.loc["2024-02-01", 'Forecast_IGAE'] = Ym.loc["2024-02-01", 'IGAE']

plt.figure(figsize=(10, 6))
predicciones_actualizadas['Lower_CI_0.01_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]
predicciones_actualizadas['Upper_CI_0.01_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]
predicciones_actualizadas['Lower_CI_0.025_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]
predicciones_actualizadas['Upper_CI_0.025_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]
predicciones_actualizadas['Lower_CI_0.05_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]
predicciones_actualizadas['Upper_CI_0.05_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]
predicciones_actualizadas['Lower_CI_0.1_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]
predicciones_actualizadas['Upper_CI_0.1_IGAE'][0] = predicciones_actualizadas['Forecast_IGAE'][0]


plt.plot(Ym["IGAE"], color="black", linewidth=2)  # Asegúrate de que 'IGAE' sea el nombre correcto de tu columna
plt.plot(predicciones_actualizadas["Forecast_IGAE"], linestyle="--", color="black", linewidth=3, label="Pronóstico")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.01_IGAE'], predicciones_actualizadas['Upper_CI_0.01_IGAE'], color='peachpuff', alpha=0.5, edgecolor=None, label="99% ")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.025_IGAE'], predicciones_actualizadas['Upper_CI_0.025_IGAE'], color='coral', alpha=0.2, edgecolor=None, label="97.5% ")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.05_IGAE'], predicciones_actualizadas['Upper_CI_0.05_IGAE'], color='orangered', alpha=0.2, edgecolor=None, label="95% ")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.1_IGAE'], predicciones_actualizadas['Upper_CI_0.1_IGAE'], color='darkred', alpha=0.2, edgecolor=None, label="90% ")

plt.legend(frameon=False,loc='upper left')
plt.gca().set_xlim(Ym.index.min(), predicciones_actualizadas.index.max())

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Pronóstico VAR IGAE.png',dpi=600)
plt.show()

#############
plt.figure(figsize=(10, 6))

predicciones_actualizadas['Lower_CI_0.01_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]
predicciones_actualizadas['Upper_CI_0.01_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]
predicciones_actualizadas['Lower_CI_0.025_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]
predicciones_actualizadas['Upper_CI_0.025_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]
predicciones_actualizadas['Lower_CI_0.05_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]
predicciones_actualizadas['Upper_CI_0.05_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]
predicciones_actualizadas['Lower_CI_0.1_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]
predicciones_actualizadas['Upper_CI_0.1_Expectativas'][0] = predicciones_actualizadas['Forecast_Expectativas'][0]

predicciones_actualizadas.loc["2024-02-01", 'Forecast_Expectativas'] = Ym.loc["2024-02-01", 'Expectativas']

plt.plot(Ym["Expectativas"], color="black", linewidth=2)  # Asegúrate de que 'Expectativas' sea el nombre correcto de tu columna
plt.plot(predicciones_actualizadas["Forecast_Expectativas"], linestyle="--", color="black", linewidth=3, label="Pronóstico")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.01_Expectativas'], predicciones_actualizadas['Upper_CI_0.01_Expectativas'], color='violet', alpha=0.5, edgecolor=None, label="99% ")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.025_Expectativas'], predicciones_actualizadas['Upper_CI_0.025_Expectativas'], color='magenta', alpha=0.2, edgecolor=None, label="97.5%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.05_Expectativas'], predicciones_actualizadas['Upper_CI_0.05_Expectativas'], color='purple', alpha=0.2, edgecolor=None, label="95%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.1_Expectativas'], predicciones_actualizadas['Upper_CI_0.1_Expectativas'], color='indigo', alpha=0.2, edgecolor=None, label="90%")
plt.legend(frameon=False,loc="upper left")
plt.gca().set_xlim(Ym.index.min(), predicciones_actualizadas.index.max())
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Pronóstico VAR Expectativas.png',dpi=600)
plt.show()

##################
plt.figure(figsize=(10, 6))

# Actualizando los intervalos de confianza iniciales y el pronóstico para coincidir con el primer valor real para 'Inflación EE.UU.'
predicciones_actualizadas['Lower_CI_0.01_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]
predicciones_actualizadas['Upper_CI_0.01_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]
predicciones_actualizadas['Lower_CI_0.025_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]
predicciones_actualizadas['Upper_CI_0.025_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]
predicciones_actualizadas['Lower_CI_0.05_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]
predicciones_actualizadas['Upper_CI_0.05_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]
predicciones_actualizadas['Lower_CI_0.1_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]
predicciones_actualizadas['Upper_CI_0.1_Inflación EE.UU.'][0] = predicciones_actualizadas['Forecast_Inflación EE.UU.'][0]

# Actualizando el pronóstico para 'Inflación EE.UU.' para una fecha específica
predicciones_actualizadas.loc["2024-02-01", 'Forecast_Inflación EE.UU.'] = Ym.loc["2024-02-01", 'Inflación EE.UU.']

# Graficando los valores reales de 'Inflación EE.UU.' y el pronóstico actualizado
plt.plot(Ym["Inflación EE.UU."], color="black", linewidth=2)  # Asegúrate de que 'Inflación EE.UU.' sea el nombre correcto de tu columna
plt.plot(predicciones_actualizadas["Forecast_Inflación EE.UU."], linestyle="--", color="black", linewidth=3, label="Pronóstico")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.01_Inflación EE.UU.'], predicciones_actualizadas['Upper_CI_0.01_Inflación EE.UU.'], color='grey', alpha=1, edgecolor=None, label="99%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.025_Inflación EE.UU.'], predicciones_actualizadas['Upper_CI_0.025_Inflación EE.UU.'], color='darkgrey', alpha=1, edgecolor=None, label="97.5%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.05_Inflación EE.UU.'], predicciones_actualizadas['Upper_CI_0.05_Inflación EE.UU.'], color='silver', alpha=1, edgecolor=None, label="95%")
plt.fill_between(predicciones_actualizadas.index, predicciones_actualizadas['Lower_CI_0.1_Inflación EE.UU.'], predicciones_actualizadas['Upper_CI_0.1_Inflación EE.UU.'], color='lightgrey', alpha=1, edgecolor=None, label="90%")
plt.legend(frameon=False)
plt.gca().set_xlim(Ym.index.min(), predicciones_actualizadas.index.max())
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.savefig('Pronóstico_VAR_Inflación_EE.UU..png', dpi=600)
plt.show() 
predicciones_actualizadas.to_csv("Pronosticos.csv", index=False)

#### Impulse Response Analysis
irf = results.irf(10)
irf.plot(orth=False,figsize=(14, 12))
plt.savefig('Impulso respuesta.png',dpi=600)
irf.plot_cum_effects(orth=False,figsize=(14, 12))
plt.savefig('Respuestas acumuladas.png',dpi=300)

###Forecast Error Variance Decomposition (FEVD)
fevd = results.fevd(5)
fig = results.fevd(20).plot(figsize=(10, 20))
fig.suptitle('', fontsize=0)
plt.subplots_adjust(hspace=0.5)
for ax in plt.gcf().axes:
    if ax.get_legend():
        ax.get_legend().remove()
plt.savefig('Descomposición de la Varianza del Error de Pronóstico.png',dpi=300)

##### Prueba de causalidad
variables = ['TIIE', 'Inflación', 'IGAE', 'Expectativas']
causality_results = {}

# Almacenando los resultados de las pruebas de causalidad
for var1 in variables:
    for var2 in variables:
        if var1 != var2:
            test_result = results.test_causality(var1, [var2], kind='f')
            # Aquí creamos una clave que es una cadena, no una tupla
            key = f'{var2} causa a {var1}'
            causality_results[key] = {
                'Conclusion': "Se puede rechazar la hipótesis nula de no causalidad (p-value < 0.05)"
                              if test_result.pvalue < 0.05 else "No se puede rechazar la hipótesis nula de no causalidad (p-value >= 0.05)"
            }

# Convertimos directamente el diccionario a DataFrame sin usar append
results_df = pd.DataFrame(list(causality_results.items()), columns=['Test', 'Result'])

# Dividimos la columna 'Test' para obtener las columnas 'Causa' y 'Efecto'
results_df[['Causa', 'Efecto']] = results_df['Test'].str.split(' causa a ', expand=True)

# Eliminamos la columna 'Test' ya que no la necesitamos más
results_df.drop('Test', axis=1, inplace=True)

# Reordenamos las columnas para que 'Conclusion' sea la última
results_df = results_df[['Causa', 'Efecto', 'Result']]

# Renombramos la columna 'Result' a 'Conclusion'
results_df.rename(columns={'Result': 'Conclusion'}, inplace=True)

# Mostramos el DataFrame final
results_df
results_df.to_csv("Resultados causalidad.csv", index=False)
####### Residuos 
residuos = results.resid

###### Varianza constante
plt.plot(residuos["Inflación"])
plt.show()
I = model_fitted.endog_lagged[:, -1]
I = I[-70:]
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
ljung_box_result = acorr_ljungbox(residuos["Inflación"], lags=[15], return_df=True)

lj=ljung_box_result.values[0][1]

if lj < 0.05:
    print(f"Para la variable {column}, rechazamos la hipótesis nula de no autocorrelación en los residuos.\n")
else:
    print(f"Para la variable {column}, no podemos rechazar la hipótesis nula de no autocorrelación en los residuos.\n")

#### Normalidad 
def jarque_bera(resids, axis=0):
    resids = np.atleast_1d(np.asarray(resids, dtype=float))
    if resids.size < 2:
        raise ValueError("resids must contain at least 2 elements")
    # Calculate residual skewness and kurtosis
    skew = stats.skew(resids, axis=axis)
    kurtosis = 3 + stats.kurtosis(resids, axis=axis)

    # Calculate the Jarque-Bera test for normality
    n = resids.shape[axis]
    jb = (n / 6.) * (skew ** 2 + (1 / 4.) * (kurtosis - 3) ** 2)
    jb_pv = stats.chi2.sf(jb, 2)

    return jb, jb_pv, skew, kurtosis


jb_statistic, jb_pvalue, _, _ = jarque_bera(residuos["TIIE"])

# Muestra los resultados
print(f"Estadística de Jarque-Bera: {jb_statistic}, p-valor: {jb_pvalue}")

# Interpreta los resultados
if jb_pvalue < 0.05:
    print("Rechazamos la hipótesis nula de normalidad.")
else:
    print("No podemos rechazar la hipótesis nula de normalidad.")

###### Media cero
t_statistic, p_value = stats.ttest_1samp(residuos["Inflación"], 0)

print(f"Estadística t: {t_statistic}, p-valor: {p_value}")

if p_value < 0.05:
    print("Rechazamos la hipótesis nula, lo que sugiere que la media de los residuos no es cero.")
else:
    print("No podemos rechazar la hipótesis nula, lo que sugiere que la media de los residuos es cero.")

