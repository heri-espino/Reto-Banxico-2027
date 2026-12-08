"""Comandos para consultar y regenerar las figuras de 2024."""

import argparse
from pathlib import Path

from retobanxico import DATOS_2024, RAIZ_REPOSITORIO
from retobanxico.graficas import catalogo, exportar_figuras


def main():
    """Ejecuta el catálogo desde la terminal."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "figuras", nargs="*", help="Identificadores, por ejemplo g001 g023b"
    )
    parser.add_argument(
        "--listar", action="store_true", help="Mostrar las gráficas disponibles"
    )
    parser.add_argument(
        "--datos", type=Path, default=DATOS_2024, help="Directorio datos/2024"
    )
    parser.add_argument(
        "--salida",
        type=Path,
        default=RAIZ_REPOSITORIO / "graficas",
        help="Directorio de destino",
    )
    parser.add_argument(
        "--formato",
        choices=["pdf", "svg", "png"],
        action="append",
        help="Formatos (por defecto, PDF y SVG)",
    )
    opciones = parser.parse_args()

    if opciones.listar:
        print(*catalogo(), sep="\n")
        return

    try:
        rutas = exportar_figuras(
            *opciones.figuras,
            datos=opciones.datos,
            salida=opciones.salida,
            formatos=opciones.formato or ("pdf", "svg"),
        )
    except ValueError as error:
        parser.error(str(error))

    print(f"{len(rutas)} archivos generados en {opciones.salida.resolve()}")


if __name__ == "__main__":
    main()
