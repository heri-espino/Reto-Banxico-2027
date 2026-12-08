"""Gráfica 061: credito vigente mexico.

Ensayo de 2024, credito_vigente.py.
"""

import matplotlib.pyplot as plt
import pandas as pd

from retobanxico import DATOS_2024


def crear(datos=DATOS_2024):
    """Construye la figura con la instantánea indicada de los datos."""
    # -*- coding: utf-8 -*-

    df = pd.read_csv(
        datos / "ensayo_hector" / "credito_vigente_a_empresas.csv",
        encoding="ISO-8859-1",
    )
    df1 = pd.read_csv(
        datos / "ensayo_hector" / "credito_vigente_consumo_y_vivienda.csv",
        encoding="ISO-8859-1",
    )
    # Converting dates
    df["Fecha"] = pd.to_datetime(df["Fecha"], format="%d/%m/%Y")
    df1["Fecha"] = pd.to_datetime(df["Fecha"], format="%d/%m/%Y")
    # Filtering to keep only data from 2021 onwards
    plt.figure(figsize=(10, 6))
    plt.plot(df["Fecha"], df["Banca comercial"], label="Banca comercial", color="red")
    plt.plot(
        df["Fecha"],
        df["Banca de desarrollo"],
        label="Banca de desarrollo",
        color="black",
    )
    plt.plot(df1["Fecha"], df1["Vivienda"], label="Vivienda", color="blue")
    plt.plot(df1["Fecha"], df1["Consumo"], label="Consumo", color="green")
    plt.legend(frameon=False)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    return {"g061_credito_vigente_mexico": plt.gcf()}
