"""Política de ejes Banxico: ticks reales, límites conservadores y barras recortadas."""

import math

import matplotlib.dates as mdates
import numpy as np
from matplotlib.category import StrCategoryConverter
from matplotlib.ticker import AutoLocator, FixedLocator, MaxNLocator, NullLocator


def _cerca(a, b, span):
    return abs(a - b) <= max(1e-9, span * 1e-8)


def _limites(ax, eje):
    return (ax.get_xlim, ax.set_xlim, ax.get_autoscalex_on) if eje == "x" else (
        ax.get_ylim, ax.set_ylim, ax.get_autoscaley_on
    )


def _numerico(ax, axis, eje):
    """Rejilla uniforme cuando es viable; no expande regiones intencionalmente truncadas."""
    get_lim, set_lim, auto = _limites(ax, eje)
    lo, hi = get_lim()
    span = hi - lo
    if not np.isfinite([lo, hi]).all() or span <= 0:
        return
    data_lo, data_hi = ax.dataLim.intervalx if eje == "x" else ax.dataLim.intervaly
    # Límites explícitos en x conservan la ventana histórica exacta.
    expand_lo = auto() or (eje == "y" and np.isfinite(data_lo) and data_lo >= lo)
    expand_hi = auto() or (eje == "y" and np.isfinite(data_hi) and data_hi <= hi)
    expo = math.floor(math.log10(span / 7))
    opciones = []
    for power in range(expo - 1, expo + 2):
        for mantissa in (1, 2, 2.5, 5):
            step = mantissa * 10.0 ** power
            low = math.floor(lo / step + 1e-8) * step
            high = math.ceil(hi / step - 1e-8) * step
            n = round((high - low) / step)
            if not 3 <= n <= 11:
                continue
            if not expand_lo and not _cerca(low, lo, span):
                continue
            if not expand_hi and not _cerca(high, hi, span):
                continue
            extra = (lo - low + high - hi) / span
            if extra > .22:
                continue
            score = abs(n - 6) + 8 * max(0, extra)
            opciones.append((score, low, high, step, n))
    if opciones:
        _, low, high, step, n = min(opciones)
        set_lim(low, high, auto=False)
        ticks = low + np.arange(n + 1) * step
        ticks[np.isclose(ticks, 0, atol=step * 1e-8)] = 0
        axis.set_major_locator(FixedLocator(ticks))
    else:
        # Conservar límites explícitos no divisibles; etiquetar ambos extremos
        # sin aglomerar una etiqueta cercana. El paso extremo puede ser irregular.
        original = np.asarray(axis.get_majorticklocs(), dtype=float)
        original = original[np.isfinite(original)]
        step = np.median(np.diff(original)) if len(original) > 1 else span / 5
        ticks = [lo, *(v for v in original
                       if lo + .4 * step < v < hi - .4 * step), hi]
        axis.set_major_locator(FixedLocator(ticks))


def _bordes(ax, axis, eje):
    """Añadir marcas de borde sin alterar etiquetas ni observaciones."""
    if not isinstance(axis.get_minor_locator(), NullLocator):
        return
    lo, hi = _limites(ax, eje)[0]()
    if not np.isfinite([lo, hi]).all() or lo >= hi:
        return
    ticks = np.asarray(axis.get_majorticklocs(), dtype=float)
    if not len(ticks):
        return  # Eje deliberadamente oculto o legado sin ticks.
    edges = [v for v in (lo, hi)
             if not any(_cerca(v, t, hi - lo) for t in ticks)]
    if edges:
        axis.set_minor_locator(FixedLocator(edges))
        ax.tick_params(axis=eje, which="minor", length=3, width=.75, direction="out")


def aplicar_ejes(ax):
    """Alinear la intersección de spines sin cortar datos ni alterar escalas especiales."""
    if not ax.axison:
        return
    for eje, axis, spine in (("x", ax.xaxis, "bottom"), ("y", ax.yaxis, "left")):
        if not axis.get_visible() or axis.get_scale() != "linear":
            continue
        if not ax.spines[spine].get_visible() and not (
            eje == "y" and ax.spines["right"].get_visible()
        ):
            continue
        shared = ax.get_shared_x_axes() if eje == "x" else ax.get_shared_y_axes()
        locator = axis.get_major_locator()
        converter = axis.get_converter()
        # Escalas gemelas/compartidas mantienen la ventana común. Fechas mantienen
        # el corte real; un límite parcial recibe un tick sin etiqueta.
        if len(shared.get_siblings(ax)) == 1:
            if isinstance(locator, mdates.AutoDateLocator):
                lo, hi = _limites(ax, eje)[0]()
                years = (hi - lo) / 365.25
                if years >= 3:
                    step = max(1, math.ceil(years / 10))
                    axis.set_major_locator(mdates.YearLocator(base=step))
                    axis.set_major_formatter(mdates.DateFormatter("%Y"))
            elif (converter is None and axis.get_units() is None
                  and isinstance(locator, (AutoLocator, MaxNLocator))):
                _numerico(ax, axis, eje)
        # Las etiquetas categóricas permanecen centradas. Las marcas entre
        # categorías se añaden solo cuando son regulares y no hay ticks menores.
        if eje == "x" and isinstance(converter, StrCategoryConverter):
            ticks = np.asarray(axis.get_majorticklocs(), dtype=float)
            lo, hi = ax.get_xlim()
            if len(ticks) >= 2 and isinstance(axis.get_minor_locator(), NullLocator):
                visible = ticks[(ticks >= lo) & (ticks <= hi)]
                if len(visible) >= 2 and np.allclose(np.diff(visible), np.diff(visible)[0]):
                    edges = np.r_[lo, (visible[:-1] + visible[1:]) / 2, hi]
                    axis.set_minor_locator(FixedLocator(edges))
                    ax.tick_params(axis="x", which="major", length=0)
                    ax.tick_params(axis="x", which="minor", length=3, width=.75)
        _bordes(ax, axis, eje)


def ticks_anuales_indexados(ax, fechas, *, ancho=.8):
    """Ticks en el inicio de cada año de una serie de barras sobre índices enteros."""
    years = np.asarray(fechas.dt.year)
    idx = np.flatnonzero(np.r_[True, years[1:] != years[:-1]])
    ticks = idx - ancho / 2
    ax.set_xticks(ticks, [str(int(years[i])) for i in idx])
    # Mostrar íntegra la primera y última barra, sin inventar períodos.
    ax.set_xlim(-ancho / 2, len(years) - 1 + ancho / 2)


def marcar_barras_recortadas(ax, barras, *, decimales=0, solo_extremos=False):
    """Marca cada barra que cruza límites fijados por el autor; etiqueta valores reales."""
    lo, hi = ax.get_ylim()
    span = hi - lo
    clipped = []
    for bar in barras:
        value = bar.get_y() + bar.get_height()
        if not np.isfinite(value) or lo <= value <= hi:
            continue
        high = value > hi
        center = bar.get_x() + bar.get_width() / 2
        y = hi - .065 * span if high else lo + .065 * span
        half = bar.get_width() * .60
        # Dos trazos rojos sobre una banda blanca, con geometría relativa.
        for offset, color, lw in ((0, "white", 3), (.016, "red", 1),
                                  (-.016, "red", 1)):
            level = y + offset * span
            ax.plot([center - half, center + half],
                    [level + .008 * span, level - .008 * span],
                    color=color, linewidth=lw, scalex=False, scaley=False, zorder=5)
        clipped.append((value, center, y, high))
    if solo_extremos:
        clipped = [extreme for high in (False, True)
                   if (subset := [v for v in clipped if v[3] == high])
                   for extreme in [max(subset) if high else min(subset)]]
    for i, (value, center, y, high) in enumerate(clipped):
        # Alternar lado de las etiquetas cercanas para evitar solapamientos.
        offset = -8 if i % 2 == 0 else 8
        ax.annotate(f"{value:,.{decimales}f}", (center, y),
                    xytext=(offset, 0), textcoords="offset points",
                    ha="right" if offset < 0 else "left", va="center",
                    zorder=6)
