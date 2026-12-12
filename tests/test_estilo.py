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


    def test_ejes_limites_y_barras_recortadas(self):
        with contexto():
            fig, ax = plt.subplots()
            try:
                bars = ax.bar([0, 1, 2], [-20000, 4000, 300])
                ax.set_ylim(-500, 1000)
                aplicar(fig)
                np.testing.assert_allclose(ax.get_yticks(), np.arange(-500, 1001, 250))
                self.assertEqual(ax.get_ylim(), (-500, 1000))
                np.testing.assert_array_equal([b.get_height() for b in bars], [-20000, 4000, 300])
            finally:
                plt.close(fig)

    def test_ejes_lineales_extremos(self):
        with contexto():
            fig, ax = plt.subplots()
            try:
                ax.plot([2019, 2020, 2021], [-2.1, 2.45, 0])
                ax.set_ylim(bottom=-2.5)
                aplicar(fig)
                ticks = ax.get_yticks()
                np.testing.assert_allclose([ticks[0], ticks[-1]], ax.get_ylim())
                self.assertLessEqual(ax.get_ylim()[0], -2.5)
                self.assertGreaterEqual(ax.get_ylim()[1], 2.45)
            finally:
                plt.close(fig)

    def test_ejes_fechas_y_categorias(self):
        import datetime

        with contexto():
            fig, (date_ax, cat_ax) = plt.subplots(1, 2)
            try:
                start = datetime.date(2019, 1, 1)
                end = datetime.date(2024, 3, 1)
                date_ax.plot([start, end], [0, 1])
                date_ax.set_xlim(start, end)
                old = date_ax.get_xlim()
                cat_ax.bar(["China", "México", "Brasil"], [2, 3, 4])
                aplicar(fig)
                self.assertEqual(date_ax.get_xlim(), old)
                self.assertTrue(any(np.isclose(date_ax.get_xticks(), old[0])))
                self.assertTrue(any(np.isclose(date_ax.xaxis.get_minorticklocs(), old[1])))
                self.assertEqual([t.get_text() for t in cat_ax.get_xticklabels()],
                                 ["China", "México", "Brasil"])
                self.assertTrue(any(np.isclose(cat_ax.xaxis.get_minorticklocs(), cat_ax.get_xlim()[0])))
            finally:
                plt.close(fig)

    def test_graficas_005_006_tienen_ticks_y_valores_reales(self):
        figuras = crear_figuras("g005", "g006")
        try:
            for fig in figuras.values():
                ax = fig.axes[0]
                self.assertGreater(len(ax.get_xticks()), 4)
                self.assertAlmostEqual(ax.get_xticks()[0], ax.get_xlim()[0])
                self.assertAlmostEqual(ax.get_yticks()[0], ax.get_ylim()[0])
            payroll = figuras["g005_nomina_no_agricola_estados_unidos"].axes[0]
            self.assertIn("-20,477", [t.get_text() for t in payroll.texts])
            self.assertIn("4,615", [t.get_text() for t in payroll.texts])
        finally:
            for fig in figuras.values():
                plt.close(fig)
