"""Estilo editorial inspirado en el Informe Trimestral enero–marzo de 2026."""

import matplotlib as mpl
import numpy as np
from cycler import cycler
from matplotlib.colors import to_hex
from matplotlib.text import Text
from matplotlib.ticker import AutoLocator, MaxNLocator

from .fuentes import registrar

PALETA = (
    "#000000", "#0000ff", "#ff0000", "#00b050", "#7030a0",
    "#0070c0", "#ed7d31", "#808080",
)
# Conservar identidades cromáticas, incluida la distinción entre datos y pronósticos.
COLORES = {
    "#008000": "#00b050",
    "#800080": "#7030a0",
    "#ffa500": "#ed7d31",
}
PARAMETROS = {
    "font.family": "Poppins",
    "font.size": 10,
    "axes.titlesize": 10,
    "axes.labelsize": 10,
    "axes.labelcolor": "#000000",
    "axes.edgecolor": "#000000",
    "axes.linewidth": 0.75,
    "axes.grid": False,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.prop_cycle": cycler(color=PALETA),
    "axes.unicode_minus": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "lines.linewidth": 1.25,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "xtick.major.width": 0.75,
    "ytick.major.width": 0.75,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "legend.frameon": False,
    "legend.handlelength": 2.5,
    "legend.borderaxespad": 0.3,
    "legend.labelspacing": 0.25,
    "legend.columnspacing": 1.0,
}


def contexto():
    """Contexto local: no cambia la configuración global de Matplotlib."""
    registrar()
    return mpl.rc_context(PARAMETROS)


def _extremos(ax, eje):
    """Alinea extremos automáticos de ejes lineales numéricos a ticks principales.

    No altera límites deliberados, fechas, categorías, escalas logarítmicas
    ni ejes compartidos: esos casos conservan su dominio original.
    """
    axis = ax.xaxis if eje == "x" else ax.yaxis
    get_lim = ax.get_xlim if eje == "x" else ax.get_ylim
    set_lim = ax.set_xlim if eje == "x" else ax.set_ylim
    auto = ax.get_autoscalex_on() if eje == "x" else ax.get_autoscaley_on()
    compartidos = ax.get_shared_x_axes() if eje == "x" else ax.get_shared_y_axes()
    if (not auto or axis.get_scale() != "linear" or axis.get_units() is not None
            or axis.get_converter() is not None
            or not isinstance(axis.get_major_locator(), (AutoLocator, MaxNLocator))
            or len(compartidos.get_siblings(ax)) > 1):
        return
    lo, hi = get_lim()
    if not np.isfinite([lo, hi]).all() or lo >= hi:
        return
    ticks = np.asarray(axis.get_major_locator().tick_values(lo, hi))
    inferiores = ticks[ticks <= lo]
    superiores = ticks[ticks >= hi]
    if inferiores.size and superiores.size:
        nuevo = (inferiores[-1], superiores[0])
        if nuevo[1] - nuevo[0] <= 1.5 * (hi - lo):
            set_lim(nuevo)


def aplicar(figura):
    """Normaliza artistas de figuras heredadas sin cambiar datos ni modelos."""
    registrar()
    for ax in figura.axes:
        ax.grid(False, which="both", axis="both")
        # Un eje secundario derecho o superior puede necesitar su propio spine.
        for lado, spine in ax.spines.items():
            if lado in ("left", "bottom"):
                # No reactivar ejes ocultos intencionalmente.
                pass
            elif lado == "right" and ax.yaxis.get_ticks_position() != "right":
                spine.set_visible(False)
            elif lado == "top" and ax.xaxis.get_ticks_position() != "top":
                spine.set_visible(False)
            spine.set_linewidth(0.75)
            spine.set_edgecolor("black")
        ax.tick_params(which="major", direction="out", length=3, width=0.75)
        ax.tick_params(which="minor", direction="out", width=0.6)
        for linea in ax.lines:
            try:
                color = to_hex(linea.get_color())
            except (ValueError, TypeError):
                continue
            if color in COLORES:
                linea.set_color(COLORES[color])
            # Conservar líneas de referencia y rupturas de eje finas.
            ancho = linea.get_linewidth()
            if 1 <= ancho <= 3:
                linea.set_linewidth(1.25 if ancho < 2 else 1.6)
        for parche in ax.patches:
            color = to_hex(parche.get_facecolor())
            if color in COLORES:
                parche.set_facecolor(COLORES[color])
        if ax.get_legend() is not None:
            ax.get_legend().set_frame_on(False)
            for linea in ax.get_legend().get_lines():
                color = to_hex(linea.get_color())
                if color in COLORES:
                    linea.set_color(COLORES[color])
            for parche in ax.get_legend().get_patches():
                color = to_hex(parche.get_facecolor())
                if color in COLORES:
                    parche.set_facecolor(COLORES[color])
        _extremos(ax, "x")
        _extremos(ax, "y")
    for texto in figura.findobj(match=Text):
        texto.set_fontfamily("Poppins")
    return figura
