#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 21 21:35:59 2023

@author: maryjosemacias
"""

# GRÁFICO DE PRODUCCIÓN INDUSTRIAL 
import pandas as pd
import matplotlib.pyplot as plt

pindus = pd.read_csv('/Users/maryjosemacias/Desktop/Reto Banxico 2024/produccionindustrial.csv')
pindus["Periodo"] = pd.to_datetime(pindus["Periodo"], format='%d/%m/%y', errors='coerce')
pindus.set_index("Periodo", inplace=True)

fig, ax = plt.subplots()

plt.plot(pindus.index, pindus["Total"], label='Total')
plt.plot(pindus.index, pindus["Manufacturas"], label='Manufacturas')
plt.plot(pindus.index, pindus["Mineria"], label='Minería')
plt.plot(pindus.index, pindus["Electricidadgas"], label='Electricidad y Gas')
plt.axhline(y=100, alpha=0.5, color="black")

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y'))
plt.text(pindus.index[-1], 76.5, 'Octubre', ha='right', va='bottom')

plt.tight_layout()

plt.legend(["Total", "Manufacturas", "Minería", "Electricidad y Gas"], frameon=False,
           bbox_to_anchor=(0.65, 0.4))

plt.savefig('/Users/maryjosemacias/Desktop/Reto Banxico 2024/pind.png', dpi=300, bbox_inches='tight')


plt.show()


# GRÁFICO DE INFLACIÓN GENERAL (ECONOMÍAS AVANZADAS)
infea = pd.read_csv('/Users/maryjosemacias/Desktop/Reto Banxico 2024/inflacionaea.csv')
infea["Periodo"] = pd.to_datetime(infea["Periodo"], format='%d/%m/%y', errors='coerce')
infea.set_index("Periodo", inplace=True)

fig, ax = plt.subplots()

plt.plot(infea.index, infea["EstadosUnidosPCE"])
plt.plot(infea.index, infea["EstadosUnidosIPC"])
plt.plot(infea.index, infea["ZonaEuro"])
plt.plot(infea.index, infea["Japon"])
plt.plot(infea.index, infea["ReinoUnido"])
plt.plot(infea.index, infea["Canada"])

plt.axhline(y=0, alpha=0.5, color="black", linewidth=0.5)

plt.ylim(-3, 12)

ax.spines["right"].set_visible(False)
ax.spines["top"].set_visible(False)

plt.legend(["Estados Unidos (PCE) 1/", "Estados Unidos (IPC)", "Zona del euro", "Japón", "Reino Unido 2/", "Canadá"], frameon=False)

plt.text(infea.index[-1], 0.9, 'Octubre', ha='right', va='bottom')
plt.text(infea.index[-1], 0.1, 'Septiembre', ha='right', va='bottom', color="#1f77b4")

plt.savefig('/Users/maryjosemacias/Desktop/Reto Banxico 2024/infea.png', dpi=300, bbox_inches='tight')


plt.show()

# GRÁFICO DE INFLACIÓN SUBYACENTE (ECONOMÍAS AVANZADAS)
infsea = pd.read_csv('/Users/maryjosemacias/Desktop/Reto Banxico 2024/inflacionsea.csv')
infsea["Periodo"] = pd.to_datetime(infsea["Periodo"], format='%d/%m/%y', errors='coerce')
infsea.set_index("Periodo", inplace=True)

fig, ax = plt.subplots()

plt.plot(infsea.index, infsea["EstadosUnidosPCE"])
plt.plot(infsea.index, infsea["EstadosUnidosIPC"])
plt.plot(infsea.index, infsea["ZonaEuro"])
plt.plot(infsea.index, infsea["Japon"])
plt.plot(infsea.index, infsea["ReinoUnido"])
plt.plot(infsea.index, infsea["Canada"])

plt.axhline(y=0, alpha=0.5, color="black", linewidth=0.5)

plt.ylim(-3, 12)

ax.spines["right"].set_visible(False)
ax.spines["top"].set_visible(False)

plt.legend(["Estados Unidos (PCE) 1/", "Estados Unidos (IPC)", "Zona del euro", "Japón", "Reino Unido 2/", "Canadá"], frameon=False)

plt.text(infea.index[-1], 0.9, 'Octubre', ha='right', va='bottom')
plt.text(infea.index[-1], 0.1, 'Septiembre', ha='right', va='bottom', color="#1f77b4")

plt.savefig('/Users/maryjosemacias/Desktop/Reto Banxico 2024/infsea.png', dpi=300, bbox_inches='tight')


plt.show()

# GRÁFICO DEL PRODUCTO INTERNO BRUTO (MÉXICO)
pibm = pd.read_csv('/Users/maryjosemacias/Desktop/Reto Banxico 2024/pibmo.csv')
pibm["Period"] = pd.to_datetime(pibm["Period"], format='%d/%m/%y', errors='coerce')
pibm.set_index("Period", inplace=True)

fig, ax1 = plt.subplots()

pibm_reset = pibm.reset_index()


bar_plot = ax1.bar(pibm_reset.index, pibm_reset["VariacionTrimestral"], label="Variaciones trimestrales", color = "#308344")
ax1.tick_params(axis='y')
ax1.set_ylim(-6, 4)

ax2 = ax1.twinx()
line_plot = ax2.plot(pibm_reset.index, pibm_reset["Indice"], color="red", label="Índice")
ax2.tick_params(axis='y')
ax2.set_ylim(76, 116)


plt.axhline(y=100, alpha=0.5, color="black", linewidth=0.6)
ax1.spines["top"].set_visible(False)
ax2.spines["top"].set_visible(False)

handles, labels = [], []

handles.append(bar_plot[0])  # Primer elemento de las barras
labels.append("Variaciones trimestrales")

handles.append(line_plot[0])  # Primer elemento de la línea
labels.append("Índice")
