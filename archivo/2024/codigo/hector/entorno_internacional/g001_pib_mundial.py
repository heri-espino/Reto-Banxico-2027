# -*- coding: utf-8 -*-
"""
Created on Sun Feb 11 10:59:23 2024

@author: hecto
"""
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Carga de datos
PIB = pd.read_csv("Crecimiento PIB real.csv", encoding='ISO-8859-1')
Media = np.mean(PIB["Mundial"])

# Dividir los datos en dos partes: antes y después de 2024
antes_2024 = PIB[PIB["Año"] <= 2024]
desde_2024 = PIB[PIB["Año"] >= 2024]
plt.figure(figsize=(10, 6))
# Graficar los datos hasta 2023 con línea sólida
plt.plot(antes_2024["Año"], antes_2024["Mundial"], label="Mundial", color='blue',linewidth=3)
plt.plot(antes_2024["Año"], antes_2024["Avanzadas"], label="Economías avanzadas", color='green')
plt.plot(antes_2024["Año"], antes_2024["Emergentes"], label="Economías emergentes", color='red')
# Agregar China y E.U.A. con líneas sólidas
plt.plot(antes_2024["Año"], antes_2024["China"], label="China", color='purple')
plt.plot(antes_2024["Año"], antes_2024["EUA"], label="EE. UU.", color='orange')

# Graficar los datos desde 2024 con línea punteada
plt.plot(desde_2024["Año"], desde_2024["Mundial"], linestyle="--", color='blue',linewidth=3)
plt.plot(desde_2024["Año"], desde_2024["Avanzadas"], linestyle="--", color='green')
plt.plot(desde_2024["Año"], desde_2024["Emergentes"], linestyle="--", color='red')
# Agregar China y E.U.A. con líneas punteadas
plt.plot(desde_2024["Año"], desde_2024["China"], linestyle="--", color='purple')
plt.plot(desde_2024["Año"], desde_2024["EUA"], linestyle="--", color='orange')

# Línea horizontal para la media

plt.axhline(Media, color="blue", linestyle=":", label="Media mundial")
plt.axhline(0, color="black", alpha=0.9, linewidth=0.7)
plt.xlim(xmin=2016,xmax=2028)
# Configuración adicional del gráfico
plt.legend(frameon=False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

# Guardar y mostrar el gráfico
plt.savefig('PIB mundial con China y EUA.png', dpi=100)
plt.show()
