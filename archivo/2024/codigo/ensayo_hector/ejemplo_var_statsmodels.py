# -*- coding: utf-8 -*-
"""
Created on Sat Feb  3 21:47:14 2024

@author: hecto
"""

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.api import VAR
from statsmodels.tsa.base.datetools import dates_from_str

# Load example macroeconomic data from statsmodels
mdata = sm.datasets.macrodata.load_pandas().data

# Prepare the dates index
dates = mdata[['year', 'quarter']].astype(int).astype(str)
quarterly = dates["year"] + "Q" + dates["quarter"]
quarterly = dates_from_str(quarterly)

# Select the necessary data columns
mdata = mdata[['realgdp','realcons','realinv']]
mdata.index = pd.DatetimeIndex(quarterly)

# Calculate the log difference to get growth rates
data = np.log(mdata).diff().dropna()

# Create and fit the VAR model
model = VAR(data)
model_fitted = model.fit()

# Output the summary of the model
model_fitted.summary()

results = model.fit(2)

results.summary()


results.plot()
results.plot_acorr()

model.select_order(15)

results = model.fit(maxlags=15, ic='aic')

lag_order = results.k_ar


results.forecast(data.values[-lag_order:], 5)
results.plot_forecast(10)

causality_results=results.test_causality('realgdp', ['realinv', 'realcons'], kind='f')
print("Causality Test Results:")
print("-----------------------")
print("Test statistic:", causality_results.test_statistic)
print("P-value:", causality_results.pvalue)
print("Degrees of freedom:", causality_results.df)
print("Conclusion:", "Reject the null hypothesis of no causality" if causality_results.pvalue < 0.05 else "Fail to reject the null hypothesis of no causality")

whiteness_test_results=results.test_whiteness(nlags=10, adjusted=True)
print(whiteness_test_results.summary())












avg, dev = Ym["Tasa"].mean(), Ym["Tasa"].std()
A = (Ym["Tasa"] - avg) / dev
plt.plot(A)
plt.axhline(0, linestyle='--', color='k', alpha=0.3)


D = A.diff().dropna()
DD=D.diff().dropna()
plt.plot(DD)
plt.axhline(0, linestyle='--', color='k', alpha=0.3)



resultado_adf = adfuller(DD)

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

