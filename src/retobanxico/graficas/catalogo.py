"""Resuelve identificadores de gráficas y guarda los formatos de publicación."""

import re
from functools import cache
from importlib import import_module
from pathlib import Path
from pkgutil import iter_modules
from tempfile import TemporaryDirectory

import matplotlib as mpl
import matplotlib.pyplot as plt

from retobanxico import DATOS_2024, RAIZ_REPOSITORIO

from .estilo import aplicar, contexto

FORMATOS = ("pdf", "svg")
METADATOS = {
    "pdf": {"CreationDate": None},
    "svg": {"Date": None},
    "png": {},
}


@cache
def _generadores():
    paquete = import_module(__package__)
    generadores = {}
    for modulo in iter_modules(paquete.__path__):
        if not re.fullmatch(r"g[0-9]{3}[a-z]?_[a-z0-9_]+", modulo.name):
            continue
        script = import_module(f"{__package__}.{modulo.name}")
        for nombre in getattr(script, "SALIDAS", (modulo.name,)):
            if nombre in generadores:
                raise ValueError(f"Identificador de gráfica duplicado: {nombre}")
            generadores[nombre] = script.crear
    return generadores


def catalogo():
    """Devuelve los nombres de las salidas en orden alfabético."""
    return tuple(sorted(_generadores()))


def _grupos(identificadores):
    generadores = _generadores()
    seleccion = set(catalogo()) if not identificadores else set()
    for identificador in identificadores:
        coincidencias = {
            nombre
            for nombre in generadores
            if identificador in (nombre, nombre.partition("_")[0])
        }
        if not coincidencias:
            raise ValueError(
                f"No existe la gráfica {identificador!r}. Consulta --listar."
            )
        seleccion.update(coincidencias)

    grupos = {}
    for nombre in sorted(seleccion):
        grupos.setdefault(generadores[nombre], []).append(nombre)
    return grupos.items()


def _crear_grupo(crear, nombres, datos):
    abiertas = set(plt.get_fignums())
    seleccion = {}
    try:
        with contexto():
            figuras = crear(Path(datos))
            for figura in figuras.values():
                aplicar(figura)
        seleccion = {nombre: figuras[nombre] for nombre in nombres}
    except Exception as error:
        error.add_note(f"Generador: {crear.__module__}")
        raise
    finally:
        conservar = {figura.number for figura in seleccion.values()}
        for numero in set(plt.get_fignums()) - abiertas - conservar:
            plt.close(numero)
    return seleccion


def crear_figuras(*identificadores, datos=DATOS_2024):
    """Devuelve un diccionario de figuras de Matplotlib para los identificadores pedidos.

    Cada identificador puede ser el prefijo, como `g001`, o el nombre completo.
    Sin identificadores, se generan todas las figuras del catálogo.
    """
    figuras = {}
    try:
        with mpl.rc_context({"figure.max_open_warning": 0}):
            for crear, nombres in _grupos(identificadores):
                figuras.update(_crear_grupo(crear, nombres, datos))
    except Exception:
        for figura in figuras.values():
            plt.close(figura)
        raise
    return figuras


def exportar_figuras(
    *identificadores,
    datos=DATOS_2024,
    salida=RAIZ_REPOSITORIO / "graficas",
    formatos=FORMATOS,
):
    """Guarda las figuras por formato y devuelve las rutas escritas."""
    formatos = tuple(dict.fromkeys(formatos))
    if not formatos or any(formato not in METADATOS for formato in formatos):
        raise ValueError("Selecciona uno o más formatos entre pdf, svg y png.")
    grupos = _grupos(identificadores)
    salida = Path(salida)
    salida.mkdir(parents=True, exist_ok=True)
    rutas = []
    estilo = {"svg.hashsalt": "retobanxico", "svg.fonttype": "path", "pdf.fonttype": 42}
    with TemporaryDirectory(dir=salida) as carpeta_temporal, mpl.rc_context(estilo):
        temporal = Path(carpeta_temporal)
        for crear, nombres in grupos:
            figuras = _crear_grupo(crear, nombres, datos)
            try:
                for nombre, figura in figuras.items():
                    for formato in formatos:
                        archivo = f"{nombre}.{formato}"
                        figura.savefig(
                            temporal / archivo,
                            bbox_inches="tight",
                            dpi=300,
                            metadata=METADATOS[formato],
                        )
                        rutas.append(salida / formato / archivo)
            finally:
                for figura in figuras.values():
                    plt.close(figura)

        for ruta in rutas:
            ruta.parent.mkdir(parents=True, exist_ok=True)
            (temporal / ruta.name).replace(ruta)
    return rutas
