"""Pruebas del estilo editorial, independientes de los modelos económicos."""

from unittest import TestCase

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

from retobanxico.graficas import crear_figuras
from retobanxico.graficas.estilo import aplicar, contexto


class EstiloBanxico(TestCase):
    def test_estilo_y_datos(self):
        antes = mpl.rcParams["font.family"].copy()
        with contexto():
            fig, ax = plt.subplots()
            try:
                linea, = ax.plot([0, 1, 2], [2, 1, 3], color="green", label="Serie")
                ax.grid(True)
                ax.legend()
                aplicar(fig)
                np.testing.assert_array_equal(linea.get_ydata(), [2, 1, 3])
                self.assertEqual(linea.get_color(), "#00b050")
                self.assertEqual(ax.xaxis.get_ticklabels()[0].get_fontfamily(), ["Poppins"])
                self.assertFalse(ax.spines["top"].get_visible())
                self.assertFalse(ax.spines["right"].get_visible())
                self.assertFalse(ax.get_legend().get_frame_on())
                self.assertFalse(any(t.get_visible() for t in ax.get_xgridlines()))
                self.assertFalse(any(t.get_visible() for t in ax.get_ygridlines()))
            finally:
                plt.close(fig)
        self.assertEqual(mpl.rcParams["font.family"], antes)

    def test_limites_explicitos(self):
        with contexto():
            fig, ax = plt.subplots()
            try:
                ax.plot([0, 1], [0, 1])
                ax.set_xlim(0.1, 0.9)
                aplicar(fig)
                self.assertEqual(ax.get_xlim(), (0.1, 0.9))
            finally:
                plt.close(fig)

    def test_catalogo_usa_poppins(self):
        figuras = crear_figuras("g047")
        try:
            for fig in figuras.values():
                for ax in fig.axes:
                    self.assertEqual(ax.xaxis.get_ticklabels()[0].get_fontfamily(), ["Poppins"])
                    self.assertFalse(any(t.get_visible() for t in ax.get_xgridlines()))
        finally:
            for fig in figuras.values():
                plt.close(fig)
