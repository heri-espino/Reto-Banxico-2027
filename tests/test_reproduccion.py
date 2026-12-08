"""Comprueba la trazabilidad y las entradas públicas de la reproducción de 2024."""

import csv
import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from xml.etree import ElementTree

import matplotlib.pyplot as plt
import nbformat
import numpy as np
import pandas as pd
from nbclient import NotebookClient

from retobanxico import DATOS_2024, RAIZ_REPOSITORIO
from retobanxico.graficas import catalogo, crear_figuras, exportar_figuras
from retobanxico.modelos import ajustar_var, cargar_series_var, intervalos_var

SVG = "{http://www.w3.org/2000/svg}"


class Reproduccion2024(TestCase):
    def test_catalogo_publicado_y_exportacion(self):
        nombres = set(catalogo())
        numeros = {int(nombre[1:4]) for nombre in nombres}
        self.assertTrue(set(range(1, 61)) <= numeros)

        guia = (RAIZ_REPOSITORIO / "graficas/README.md").read_text(encoding="utf-8")
        with TemporaryDirectory() as temporal:
            rutas = exportar_figuras(salida=temporal)
            self.assertEqual(len(rutas), 2 * len(nombres))
            for formato in ("pdf", "svg"):
                publicados = RAIZ_REPOSITORIO / "graficas" / formato
                self.assertEqual(
                    {p.stem for p in publicados.glob(f"*.{formato}")}, nombres
                )
                for nombre in nombres:
                    regen = Path(temporal) / formato / f"{nombre}.{formato}"
                    self.assertIn(f"]({formato}/{nombre}.{formato})", guia)
                    for archivo in (regen, publicados / regen.name):
                        if formato == "svg":
                            raiz = ElementTree.parse(archivo).getroot()
                            self.assertEqual(raiz.tag, f"{SVG}svg")
                            self.assertIsNotNone(
                                raiz.find(f".//{SVG}path"), archivo.name
                            )
                            self.assertIsNone(raiz.find(f".//{SVG}image"), archivo.name)
                        else:
                            self.assertTrue(
                                archivo.read_bytes().startswith(b"%PDF-"), archivo.name
                            )

    def test_curva_rendimientos_reproduce_observaciones(self):
        preexistente = plt.figure()
        figuras = {}
        try:
            figuras = crear_figuras("g001", "g062")
            curva = figuras["g062_curva_rendimientos_mexico"]
            self.assertIsNot(curva, preexistente)
            self.assertIsNot(curva, figuras["g001_pib_mundial"])
            meses = curva.axes[0].lines[0].get_xdata()
            rendimientos = curva.axes[0].lines[0].get_ydata()
            np.testing.assert_array_equal(meses, [1, 3, 6, 12, 36, 60, 120])
            np.testing.assert_allclose(
                rendimientos, [11.17, 11.3, 11.28, 11.145, 9.405, 9.28, 9.19]
            )
        finally:
            plt.close(preexistente)
            for figura in figuras.values():
                plt.close(figura)

    def test_var_coincide_con_tabla_original(self):
        resultado = ajustar_var(cargar_series_var())
        calculado = intervalos_var(resultado)
        original = pd.read_csv(DATOS_2024 / "consolidado/predicciones_var.csv")
        np.testing.assert_allclose(calculado[original.columns], original, rtol=1e-9)

    def test_inventario_conserva_archivos(self):
        inventario = RAIZ_REPOSITORIO / "archivo/2024/inventario.csv"
        with inventario.open(encoding="utf-8", newline="") as archivo:
            entradas = list(csv.DictReader(archivo))
        self.assertTrue(entradas)
        verificados = {}
        for entrada in entradas:
            ruta = RAIZ_REPOSITORIO / entrada["ruta_actual"]
            if ruta not in verificados:
                verificados[ruta] = hashlib.sha256(ruta.read_bytes()).hexdigest()
            self.assertEqual(verificados[ruta], entrada["sha256_original"], ruta.name)

    def test_ejecutar_cuadernos(self):
        carpeta = RAIZ_REPOSITORIO / "notebooks"
        cuadernos = sorted(carpeta.glob("*.ipynb"))
        self.assertTrue(cuadernos)
        for ruta in cuadernos:
            with self.subTest(cuaderno=ruta.name):
                cuaderno = nbformat.read(ruta, as_version=4)
                NotebookClient(
                    cuaderno,
                    timeout=120,
                    kernel_name="python3",
                    resources={"metadata": {"path": str(carpeta)}},
                ).execute(env={**os.environ, "MPLBACKEND": "Agg"})
