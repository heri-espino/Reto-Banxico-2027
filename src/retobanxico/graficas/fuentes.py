"""Instalación reproducible de Poppins desde Google Fonts, sin permisos de administrador."""

import hashlib
from functools import cache
from pathlib import Path
from urllib.request import urlopen

from matplotlib import font_manager

REVISION = "7dc16b7de42db624b902f2292b68ed9e489e5053"
URL = f"https://raw.githubusercontent.com/google/fonts/{REVISION}/ofl/poppins"
ARCHIVOS = {
    "Poppins-Regular.ttf": "0bda228ade88b0bb5aac7da2c881d0c3f64d0817",
    "Poppins-Bold.ttf": "1982f38ab21303459aa1155265052ca599fa58d1",
    "Poppins-Italic.ttf": "8631652654966ed9fe10bd5b6cda0d8337866117",
    "Poppins-BoldItalic.ttf": "43b6b9ee30852f1d94110403de25671e5533698e",
    "OFL.txt": "76df3b565672e3248a5715339d092d4cb6c75019",
}
DIRECTORIO = Path.home() / ".cache" / "retobanxico" / "poppins" / REVISION


def _sha_git(contenido):
    encabezado = f"blob {len(contenido)}\0".encode()
    return hashlib.sha1(encabezado + contenido).hexdigest()


def instalar():
    """Descarga únicamente los archivos ausentes o incorrectos y valida su identidad."""
    DIRECTORIO.mkdir(parents=True, exist_ok=True)
    for nombre, sha in ARCHIVOS.items():
        ruta = DIRECTORIO / nombre
        if ruta.is_file() and _sha_git(ruta.read_bytes()) == sha:
            continue
        with urlopen(f"{URL}/{nombre}", timeout=60) as respuesta:
            contenido = respuesta.read()
        if _sha_git(contenido) != sha:
            raise RuntimeError(f"Huella incorrecta para {nombre}")
        temporal = ruta.with_suffix(".tmp")
        temporal.write_bytes(contenido)
        temporal.replace(ruta)
    return DIRECTORIO


@cache
def registrar():
    """Registra fuentes verificadas en el proceso actual, sin modificar el sistema."""
    for nombre, sha in ARCHIVOS.items():
        ruta = DIRECTORIO / nombre
        if not ruta.is_file() or _sha_git(ruta.read_bytes()) != sha:
            raise RuntimeError(
                "Instala Poppins con python -m retobanxico.graficas.fuentes"
            )
        if ruta.suffix == ".ttf":
            font_manager.fontManager.addfont(ruta)
    return "Poppins"


if __name__ == "__main__":
    print(instalar())
